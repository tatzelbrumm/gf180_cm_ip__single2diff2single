# Migrating the single2diff2single design from IHP sg13cmos5l to gf180mcuD: assessment and plan

Written 2026-12-01 on the branch `pad_esd_exploration` of `tatzelbrumm/gf180_cm_ip__single2diff2single`, at the
owner's request: assessment and plan first, the design task only after his go. **Nothing in this file has been
started.**

> **How to read this file (added 2026-12-01, evening).** It grew during one day of decisions and keeps its history.
> The binding state for the sessions is in `docs/launch/`: `COORDINATOR_TASK.md`, `COMMON_RULES.md` and the task
> files. In this file, sections 5 (stages), 6 (decisions asked) and 8 (first compressed schedule) are superseded
> by sections 7 and 9; the model choice in section 8 is superseded by `docs/launch/COORDINATOR_TASK.md`.

Question asked: can the design in `tatzelbrumm/sg13cmos5l_cm_ip__single2diff2single` (pads) and
`tatzelbrumm/sg13cmos5l_cm_slot7` (slot circuits) be migrated to gf180mcuD, from the concept schematic, improved
for what the GF180 process offers, inside the constraint of the pad layout, mostly autonomously by a group of
Claude cloud agents, using `tatzelbrumm/claude-cloud-config` for their environment?

Evidence marks:

- **[R5]**, **[R6]**, **[R7]**: reported by one of three read-only survey agents of 2026-12-01, with file and line in
  its report; not rechecked by me. R5 = state of the GF180 port and of the cloud configuration, R6 = the slot 7
  repository, R7 = the IHP design repository. The reports are filed verbatim on the branch `sudel_buecher` of this
  repository under `sudelbuecher/logs/pad_esd_exploration/2026-11-26_fable_subagent_report_{5,6,7}_*.md`.
- **[V]** verified by me in this session (file or command named), **[I]** my inference, **[U]** unverified.

## 1. Answer in short

**Yes, with three review points for the owner and four things no agent can do.**

- The concept carries over. Nothing in it needs a device that gf180mcuD lacks: the IHP design uses only 3.3 V
  transistors, high-ohmic poly resistors, MOS capacitors, antenna diodes, a vertical PNP for the bandgap, and the
  standard pad's clamp transistors as the output stage **[R6][R7]**. The 1.2 V domain appears only as logic levels
  of the harness **[R7]**; in the GF180 harness the digital levels are 3.3 V (`CLAUDE.md` section 4), so the level
  shifters get simpler.
- Part of the schematic work exists as a proof of concept from October 2026 (section 3): driver, bias trees,
  bandgap and enable cells. The input pad's
  amplifier, the replica bias, the slot control, the top level and every layout are missing **[R5]**.
- The pad layout constraint is now known and workable: the gutted placeholder pads leave about 70 x 138 um below
  Metal3 per pad, with the output transistors and the resistor-and-diode block kept (`docs/PAD_STRUCTURES.md`
  section 16) **[V]**. The IHP pad circuits occupy about 6800 um2 (input) and 4900 um2 (output) **[R7]**; the freed
  GF180 area is about 7500 um2 **[V]**. That is close, not comfortable: the area budget is an early work package.
- The method that produced the IHP tapeout was already a sequence of cloud sessions with briefs, run logs and
  notes branches (stages C0 to C6) **[R6][R7]**. The plan below reuses it.

**Review points for the owner:** the decisions of section 6 before anything starts; a design review after the
schematic-level integration (stage G3); a release decision before anything goes to the harness (stage G5).

**What agents cannot do:** (1) confirm process options with the harness owner; (2) verify ESD robustness (the PDK
has no ESD models, `docs/PAD_STRUCTURES.md` section 7); (3) push to `tatzelbrumm/gf180mcu_ocd_chipalooza` unless
the owner grants it; (4) know the tapeout date, which is in no file I have read **[U]**.

## 2. What the IHP design is (the starting point)

| Part | What it does | Key recorded numbers |
| --- | --- | --- |
| Input pad `sg13cmos5l_IOPadSingle2Diff` | `outp - outn = 2 (pad - vref)`, output common mode `vcm`. Matched-pair differential-difference amplifier from six identical unit cells (PMOS pair with a 150 kOhm resistor between the sources); the gain is set by how the units are connected, not by a resistor ratio. Folded cascode, MOS load capacitors, common-mode feedback **[R7]** | gain 1.998 to 1.999; INL 1.06 mV; bandwidth 1.35 MHz (1.24 MHz extracted); 117 uA; input window 0.087 to 1.059 V at `vref` 0.5 V **[R7]** |
| Output pad `sg13cmos5l_IOPadDiff2Single` | `pad - vref = (vinp - vinn) / 2`. Same unit cells, folded cascode, class-AB control. **The output transistors are the pad's own clamp frames** (PMOS 546/0.6 um, NMOS 299/1 um); replica fingers in the frames set the quiescent current. Miller capacitors are PMOS in accumulation **[R7]** | gain 0.498 to 0.500; INL 7.4 mV at 3.3 V; bandwidth 1.78 MHz; 314 uA; short circuit about 50 mA; load 10 to 300 pF **[R7]** |
| Slot circuits (`slot_7`) | Banba bandgap (about 5 uA), switchable current distribution, replica bias that makes `vcm` (about 1.26 V) and the input pad's `vref` (about 0.49 V) from replicas of pad devices, enable and mode control, fail-safe level shifters **[R6]** | slot 48 to 50 uA; bandgap 3.83 to 6.37 uA over the resistor corner **[R6]** |
| Between slot and pads | Only currents and gate voltages cross: `iref` (5 uA into a diode in the pad), `vcm`, `vref`, `en_3v3`, `en_3v3_b`, and the differential signals **[R6]** | |

Weaknesses the IHP documents state themselves, to be fixed or consciously kept:

- Output pad: linear range at 3.0 V supply is +-0.6 V instead of +-1 V; phase margin 24 to 33 degrees at 1 nF;
  no post-layout verification before tapeout **[R7]**.
- Input pad: no secondary protection; at 2 kV HBM the input gates see 8.8 V **[R6][R7]**.
- Bandgap current follows the resistor corner (-21 / +28 %) **[R6]**. This is intended, not a weakness: see
  section 7.2. (An earlier version of this file listed it as a weakness to be trimmed away; corrected 2026-12-01.)
- "The taped-out design does not quite meet" its specification in two points (output pad Monte Carlo gain 0.48877
  against 0.49; input range ends at 0.980 V against 1.0 V) **[R6]**.

## 3. What exists for gf180mcuD today

On `main` of `tatzelbrumm/gf180_cm_ip__single2diff2single` (schematic level only, no layout anywhere) **[R5]**:

| Block | State | Recorded result |
| --- | --- | --- |
| Class-AB driver (`macros/ClassABDriver`) | ported, proof of concept | gain 0.4994 to 0.5001, quiescent 205 to 223 uA, phase margin 68 to 76 degrees. Fails: INL 3.5 mV against 2 mV at slow / 3.0 V / -40 C; phase margin 24.9 degrees at 1 nF |
| Bias trees (`macros/ClassABBias`) | ported | within -1.7 to +3.4 % over corners |
| Bandgap (`macros/ClassABBias/ClassABBiasBG`) | redesigned for GF180 | 5.077 uA, corners +-1.7 %, but -19 / +36 % over the resistor spread, no trim |
| Oguey-Aebischer reference (`macros/OgueyAebischerBias`) | ported, fails | supply rejection 31 to 35 dB against 50 dB; deferred |
| Enable cells (`macros/PadEnable`) | ported | enable glitch 170 to 490 mV |
| Output pad (`macros/gf180mcu_IOPadDiff2Single`) | block-level sheet | 13 checks pass with ideal surroundings |
| Input pad (`macros/gf180mcu_IOPadSingle2Diff`) | protection front end only; **the amplifier is not designed**; not 5 V tolerant | |
| Replica bias, current distribution, slot control, top level | **missing** | |

All of it assumes 3.3 V devices on a 3.3 V supply; "3.3 V assumed; 5 V optional | open" **[R5]**.

On `pad_esd_exploration` and `custom_pads_exploration` of the same repository, and on `custom_padframe` of
`tatzelbrumm/gf180mcu_ocd_chipalooza`:

- the pad frame accepts custom pads of the standard form factor (75 x 350 um); test build number 3 of the harness
  ran through to a final GDS with the placeholders, with several LVS steps not matching, as in the builds before
  **[V]** (`results/RUN3_RESULTS.md` on branch `chipalooza_artifacts_run3`, read in part);
- the placeholders gutted to their ESD devices, with 16 gate stubs and the protected node open, and the output
  transistor blocks as KLayout PCells (`scripts/pad_gut/`, `scripts/pcells/`) **[V]**;
- the pin lists of the two custom pads, taken from the IHP pads: input `outp outn vcm vref iref en_3v3 en_3v3_b`,
  output `vinp vinn vref iref en_3v3 en_3v3_b` **[R5]**.

## 4. What changes with gf180mcuD, and what can be improved

| Topic | IHP sg13cmos5l | gf180mcuD in this harness | Consequence |
| --- | --- | --- | --- |
| Supply of the pad circuits | 3.3 V pad ring, 3.3 V devices **[R7]** | The pad's protection and output transistors are 6 V devices between the pad and the **5 V** ring; a 3.3 V ring also runs through the pad; slot supplies (3.3 V and 5 V) are switched, the rings are not (`docs/PAD_STRUCTURES.md` section 6) **[V]** | **Decision D1.** Running the pad circuits on the 5 V ring with 6 V devices keeps the IHP idea (clamp transistors = output stage), makes the pad 5 V capable, and gives the headroom the IHP output pad lacks. Running them at 3.3 V keeps the October work but needs a new 3.3 V output PMOS and leaves 3.3 V gates on a pad that outside sources can pull to 5 V |
| Capacitors | no MIM; MOS capacitors, +-3 % over the swing for the Miller pair **[R7]** | MIM 1, 1.5 and 2 fF/um2 in the models **[V]** (`sm141064.ngspice`), "2 fF/um2 type B" on this shuttle **[U]** | Linear capacitors for everything in the slot. **Inside the pad MIM is not available [I]:** type B sits between the upper metals, and Metal3 to Metal5 over the whole pad are the supply rails. The pad's Miller and load capacitors stay MOS capacitors unless stage G1 finds otherwise |
| Resistors | `rhigh`, about 1.4 kOhm/sq; the bandgap relied on its temperature coefficient **[R6]** | `ppolyf_u_1k`, also 2k and 3k variants in the models **[V]** | Unit cell and bandgap re-derived, not transliterated; the bandgap is already redone **[R5]** |
| Wells | no isolation used | deep n-well available **[V]** (layer and rule decks; on this shuttle per `docs/GF180_PROCESS_OPTIONS.md` **[U]**) | Isolated NMOS for the slot's reference and bias, against substrate noise from the digital pads. Not in the pad: the pad library uses none, and it sits next to the ESD devices |
| Digital levels | 1.2 V, fail-safe shifters to 3.3 V **[R6]** | 3.3 V | With D1 = 5 V: the seven shifters reduce to a fail-safe 3.3 V to 5 V shifter in the enable path **[I]**. With D1 = 3.3 V: none |
| Trimming | none | 24 digital inputs per slot (`CLAUDE.md` section 5) | Not used. The references are meant to vary with the pad circuits, not to be trimmed to a fixed value (section 7.2). (This row proposed trim bits before the owner's correction of 2026-12-01.) |
| Input protection | primary only **[R7]** | the kept resistor-and-diode block gives about 110 Ohm and diodes to both rails behind the pad **[V]** | The input amplifier connects to the protected node; 6 V gates add margin |
| Output transistors | plain clamp fingers, replica fingers inside the frame **[R7]** | silicide-blocked fingers (ballast about 6 Ohm per finger side **[I]**), all drains on the pad, gates in 8 + 8 groups **[V]**; models `nfet_06v0_dss`, `pfet_06v0_dss` exist **[V]** | The class-AB replicas cannot be fingers of the block as it is. Either separate replica devices next to it, or a variant of the PCell with a replica finger. How well the `_dss` models describe analog operation is unknown **[U]** |
| Slot area | 537 x 273 um **[R6]** | 1274 x 413 um (`CLAUDE.md` section 5) | No area pressure in the slot |
| Layout checks | KLayout DRC and LVS, Magic LVS **[R6]** | KLayout DRC works; the KLayout LVS deck fails on the pad library's devices; Magic and netgen are what the harness uses (`docs/PAD_STRUCTURES.md` section 14) **[V]** | LVS of the pads by Magic and netgen; KLayout LVS for slot blocks without silicide-blocked devices |
| Simulation models | | mismatch model ignores the multiplier `m`, bins end at W 100 um **[R5]**; no ESD models **[V]** | Conventions for all agents; ESD stays a rule-based argument |

## 5. Plan

### 5.1 How the agents work

- **One coordinating session, many working sessions.** Each working session is a separate cloud session started
  from a brief file `docs/launch/G<stage>_<topic>_TASK.md` in this repository, on its own branch
  `claude/g<stage>-<topic>`. I recommend a fresh coordinating session started from this document, because the
  session that wrote it is long (decision D8).
- **A brief names:** the goal, the inputs (files and commits), what is out of scope, the deliverables, and the
  acceptance checks as commands with expected results. A working session ends with a run log, a summary with a
  pass / fail table, and its chat log, in its own folder on `sudel_buecher`.
- **Acceptance is by rerunning, not by reading.** The coordinating session reruns each acceptance check on the
  delivered branch before merging it into the integration branch `migration`. Exit codes and summaries are not
  evidence (rule recorded in `tatzelbrumm/claude-cloud-config`, branch `sudel_buecher` **[R5]**).
- **Rules carried over:** this repository's `CLAUDE.md`, the marks verified / inferred / unverified, messages that
  stand on their own (`docs/PROPOSALS_FOR_CLAUDE_CLOUD_CONFIG.md`, P9), no push to `main`, no push outside the named
  branch and the session's notes folder, simulation limits never loosened to make a check pass.
- **Environment:** the `gf180mcuD` environment of `tatzelbrumm/claude-cloud-config` (xschem, ngspice, CACE, Magic,
  netgen, KLayout, open_pdks `e7a6777`) **[R5]**, with proposal P8's three fixes if KLayout LVS or PCells are used.

### 5.2 Stages

| Stage | Sessions | Work | Ends with |
| --- | --- | --- | --- |
| **G0 Decisions** | owner, coordinator | Decisions of section 6; specification table frozen as a CACE-readable file | `docs/SPEC.md`, briefs for G1 |
| **G1 Foundations** (parallel) | 3 | **G1a devices:** characterise what the designers need (gm/Id tables of the chosen device family, capacitance against voltage of the MOS capacitor variants against MIM, resistor matching and temperature behaviour, how the `_dss` models behave in saturation, mismatch conventions). **G1b pads as devices:** symbols and netlists of the gutted pads with their gate groups, replica option for the output block, Magic views, Magic LVS of the gutted pads, area and layer budget of the freed zone, check of the MIM-in-pad question. **G1c test decks:** the CACE suites of both IHP pads and of the slot ported to GF180 conventions with ideal surroundings, limits from G0 | three reports; decks that fail on an empty design and pass on an ideal model |
| **G2 Concept schematics** (parallel) | 3 | **G2a input pad:** the matched-pair amplifier re-derived for the chosen supply and devices, connected to the protected node. **G2b output pad:** the October driver reworked for the decided supply with the pad's own transistors as output stage and the replica arrangement from G1b; the known failures (INL headroom, 1 nF phase margin) addressed or documented. **G2c slot:** bandgap with trim, current distribution, replica bias for `vcm` and `vref`, enable and mode control, enable shifter if needed | each block passes its G1c deck over corners; mismatch run reported |
| **G3 Integration** | 1 | Top-level schematic of slot and pads, slot-level checks (round trip input pad to output pad, modes, power-down, start-up), table "achieved against limits" | **owner's design review** |
| **G4 Layout** | about 6 | One session per block (input pad, output pad, bandgap, replica bias, control, slot assembly), as in the IHP stages C2 to C4. Each: DRC, LVS, extraction, the block's deck rerun on the extracted netlist | every block passes post-layout; slot assembled |
| **G5 Harness** | 1 to 2 | Pad views for the harness (`mag`, `lef`, `spice`, `verilog`), slot GDS with the top cell the harness expects, test build of the harness with them, the page for the harness owner | **owner's release decision** |
| **G6 Record** | 1 | As-designed description, test plan, achieved against limits, what was AI-assisted | documentation |

About 15 working sessions in all. G1 and G2 can each run three in parallel; G4 partly. My estimate of elapsed time
is one to three weeks, set mainly by simulation runs and by how quickly the review points are answered **[I]**,
with low confidence: the IHP layout and slot stages took about eleven days **[R7]**, but with the schematics
already finished.

### 5.3 Risks

| Risk | Why | Handling |
| --- | --- | --- |
| The pad area is too small | freed area about equal to the IHP circuits' area; 6 V devices and MOS capacitors are not smaller | area budget in G1b before any schematic is sized; fallback: capacitors or bias parts move to the slot edge next to the pad |
| The class-AB quiescent current cannot be set well | replicas cannot be fingers of the kept block | G1b delivers a replica option; G2b proves matching in a mismatch run before G3 |
| `_dss` models are poor in analog operation | they are ESD devices | G1a compares them with the plain 6 V devices; if doubtful, the output stage is simulated with plain devices plus explicit ballast resistors |
| ESD of the new arrangement | no models; gates of the kept transistors are now driven by analog nodes | rule-based check against the foundry manual and the kept structures; power-down must tie the gates so the transistors act as clamps again, as in the IHP pad **[R7]**; stated as unverified in the record |
| The harness expects `slot_16` as top cell | conflict with `CLAUDE.md` section 1 | decision D4; the IHP run solved it with a separate delivery repository **[R6]** |
| Results cannot be reproduced locally | the October results were never rerun in the owner's container **[R5]** | each stage's acceptance commands are written to run in IIC-OSIC-TOOLS as well |
| Many sessions write the notes branch | merge conflicts | one folder per session; fast-forward or merge, never rebase or force |

## 6. Decisions needed from the owner before G1

| | Decision | My recommendation |
| --- | --- | --- |
| **D1** | Supply and devices of the pad circuits: 5 V ring with 6 V devices, or 3.3 V with 3.3 V devices | 5 V ring with 6 V devices; the slot's reference stays at 3.3 V and delivers currents |
| **D2** | Specification: keep the IHP limits (gain 2 within 0.5 % and 1/2 within 2 %, at least 1 MHz, INL 2 mV and 10 mV, loads) and re-derive the voltage ranges for the decided supply | yes; ranges proposed in G2, frozen at the review after G3 |
| **D3** | The resistor-and-diode block in the pads: keep in place, move (two supply taps redrawn), or drop | keep in place and use it as the input's secondary protection |
| **D4** | Delivery form: a separate delivery repository with top cell `slot_16`, as for slot 7, or renaming in this repository | separate delivery repository |
| **D5** | Who pushes pad views and configuration to `tatzelbrumm/gf180mcu_ocd_chipalooza` | the owner, from a branch the agents prepare in this repository |
| **D6** | Trim bits for the bandgap on digital inputs | yes, with a default code that works untrimmed |
| **D7** | Facts to obtain from the harness owner: which MIM (metal pair) is on the shuttle, top metal thickness, deep n-well in a slot, tapeout date | the owner asks; G1 starts without them, G2c needs the first three |
| **D8** | Who coordinates, and with which model and effort the sessions run | a fresh coordinating session started from this file; model and effort are the owner's choice |

## 7. Decisions of 2026-12-01

The owner answered section 6 on 2026-12-01 (chat log of the session on `sudel_buecher`). His answers, and what
follows from each; where a consequence is my reading, it is marked **[I]** and open to correction.

| | Answer | Consequence for the plan |
| --- | --- | --- |
| D1 | "yes, 5V devices, although in practice this ring may be operated at 3.3V" | 6 V devices (`*_06v0`) in the pads. The circuits must work with the ring at 3.3 V as well as at 5 V **[I]**: design supply range 3.0 to 5.5 V, voltage ranges stated per supply. The October schematics (3.3 V devices) are reworked |
| D2 | "yes in a first shot" | IHP limits kept; ranges re-derived in G2 |
| D3 | "keep in place unless you have to move them out of the way of your layout agents" | resistor-and-diode block stays; moving it is a layout-stage option, with its supply taps redrawn |
| D4 | "eventually, yes: https://github.com/tatzelbrumm/gf180_cm_slot16/. But work in gf180_cm_ip__single2diff2single branches for development" | development on branches of this repository; delivery to `tatzelbrumm/gf180_cm_slot16` (exists, `main` at `0033b25` **[V]**) at stage G5 |
| D5 | "ask me when you want to push yourself" | no push to `tatzelbrumm/gf180mcu_ocd_chipalooza` or `tatzelbrumm/gf180_cm_slot16` without asking first |
| D6 | "no trim bits for the bandgap, but an optional Oguey-Aebischer reference. Both should match the devices used for input and output pads, and the devices used in input and output pads should match where feasible" | G2c: bandgap and Oguey-Aebischer reference both in 6 V devices, selectable; no trim. G2a / G2b share unit cells and device sizes; the references and the replica bias use the same devices. The October Oguey-Aebischer port fails its supply rejection limit **[R5]** and is redone |
| D7 | "when in doubt, don't use extra process features. Makes the pad design more portable across process options. Final review date is 4 November 2027." | no MIM, no deep n-well. **[I]** this also argues for the plain poly resistor `ppolyf_u` (350 Ohm/sq) over the optional `ppolyf_u_1k`; the unit cell's degeneration resistor then needs about three times the squares, which costs pad area. G1b quantifies it before the choice is fixed |
| D8 | asked for my opinion on model and effort; see the session's reply of 2026-12-01 | open until the owner decides |

Changes to section 5.2 that follow: stage G1a characterises the 6 V devices at 3.3 V and at 5 V supply; the
improvement list of section 4 loses MIM, deep n-well and trimming; what remains as improvement over the IHP design
is the supply headroom at 5 V, the secondary protection of the input, and the simpler level shifting.

### 7.1 Later on 2026-12-01

- On D1 the owner confirmed my reading and added: "voltage/ESD stability and headroom is the biggest design problem
  with these pads." Consequence: every concept schematic (G2) is judged first on headroom at the low end of the
  supply range (3.0 V), on the voltage each device sees at the high end (5.5 V), and on what the pad pin does to
  the circuit when it is driven outside the rails or when the ring is unpowered; the integration stage (G3)
  reports these three per block before anything else.
- On D7 he decided: "allow high poly resistors, so you can migrate as much of the schematics of ihp as possible."
  Consequence: the high-ohmic poly resistor is allowed; the unit cell keeps its IHP form. Of the variants in the
  models (`ppolyf_u_1k`, `_2k`, `_3k`), only `ppolyf_u_1k` is named for this shuttle in
  `docs/GF180_PROCESS_OPTIONS.md` **[U]**; the October schematics use `ppolyf_u_3k` in places **[R5]**. G1a uses
  `ppolyf_u_1k` unless the harness owner confirms the others.
- The review date is not settled: the owner wrote 4 November 2027 and then 4 November 2026; the second lies before
  the day it was written (2026-12-01). Asked; no answer yet.

## 8. Compressed schedule for a layout on 4 December 2026

The owner stated on 2026-12-01 that a layout is needed on 4 December 2026 and that the flow established for the IHP
run makes that possible. My assessment: the staged plan of section 5 does not fit into three days. A reduced first
version might, with these changes, and I would not promise it: the IHP layout stages took about eleven days with
finished schematics **[R7]**, and here the input amplifier, the replica bias and the slot control are not yet
designed **[R5]**.

**What changes against section 5:**

- **No waiting between stages.** Foundations and concept schematics start together (six sessions, briefs in
  `docs/launch/`). The schematic sessions begin from stated assumptions and switch to the foundation results as
  they are pushed.
- **The owner's design review does not block.** The coordinator publishes the table "achieved against limits" when
  the integration runs; layout starts for each block as soon as its schematic passes, unless the owner stops it.
- **Scope of the first version:** both pads with their circuits; in the slot the bandgap, the current
  distribution, the replica bias and the control. The Oguey-Aebischer reference comes only if time remains, as in
  the IHP run **[R7]**.
- **Verification of the first version:** DRC, layout-versus-schematic with Magic and netgen, and the pads' decks on
  the extracted netlists at the typical corner. Full corners, mismatch after layout, and the documentation stage
  follow after 4 December.
- **Models:** Opus 5.5 for all working sessions (the owner's rule: where thoroughness costs time, prefer the faster
  model); the session that wrote this plan (Fable 5.2) coordinates and reviews the three concept schematics.

**Timetable (days end at midnight UTC):**

| Day | Work | Result |
| --- | --- | --- |
| 1 December | six sessions: `g1-devices`, `g1-pad-devices`, `g1-test-decks`, `g2-input-pad`, `g2-output-pad`, `g2-slot` | device tables, pad subcircuits and room map, decks; first schematics |
| 2 December | schematics pass their decks; integration sheet of slot and pads; layout sessions start per block as schematics pass | "achieved against limits" at schematic level |
| 3 December | layouts of both pads and the slot blocks; DRC, LVS, extraction; slot assembly | blocks pass post-layout at typical |
| 4 December | harness views, test build, delivery to `tatzelbrumm/gf180_cm_slot16` (push only with the owner's consent), fixes | layout delivered, with a list of what is not verified |

**Fallbacks, decided as the days go:**

1. One pad's circuit is not ready: that pad ships gutted with its gates tied off (a protected analog pad without
   amplifier) and the other pad ships complete.
2. Neither pad's circuit is ready: the slot ships with the standard analog pads `gf180mcu_ocd_io__asig_5p0`, which
   is what `main` of the harness fork has today, and the circuits that exist go into the slot.

**Branches:** `migration` (integration, created from `pad_esd_exploration`), one `claude/g<stage>-<topic>` branch per
session, notes under `sudelbuecher/logs/migration/` on `sudel_buecher`. This follows the owner's answer D4 ("work in
gf180_cm_ip__single2diff2single branches for development") **[I]**.

### 8.1 Process options: what the repository's own documents already answer (2026-12-01)

The owner asked whether `docs/GF180_PROCESS_OPTIONS.md` and `docs/OPERATING_LIMITS.md` already answer the questions I
had listed for the harness owner (section 1, "what agents cannot do", item 1; section 6, D7). Read in full **[V]**:

- `docs/GF180_PROCESS_OPTIONS.md` (the harness owner's statements of October 2026, relayed by the project owner; its
  own header says "not yet checked against the wafer.space option list") answers what the migration now needs:
  the transistors (3.3 V, and 5 V / 6 V as one device that breaks down at 6 V at the shortest length), the
  high-ohmic resistor (`ppolyf_u_1k`), that the harness is not specified for 6 V operation, that digital levels are
  3.3 V and that pads may see 5 V levels. It leaves open which MIM variant is "2 fF type B" and what the quoted top
  metal thickness means.
- With the owner's decision D7 (no MIM, no deep n-well), the two open points no longer affect the design. **Nothing
  about process options blocks the first version.** Item 1 of "what agents cannot do" is withdrawn for the first
  version; the check against the shuttle's option list stays a loose end for the record.
- `docs/OPERATING_LIMITS.md` answers no process question. It is the form the harness owner asked for ("if a 5 V
  input would destroy the circuit, say so here"), filled with the October front end's numbers for 3.3 V devices,
  where the input is not 5 V tolerant. Its last sentence states what decision D1 now does: for 5 V levels the
  protection diodes and the input devices must be 6 V devices on the 5 V supply. The integration stage rewrites
  this file from the migrated design's results.

## 7.2 The design principle: references that vary with the circuits they bias (owner, 2026-12-01)

The owner corrected the plan's view of the references: "The idea with the on-slot references is not to try to trim
the references to a fixed spec, but have the parameter variations of the references MATCH the parameter variations
of the pad drivers, so that OVERALL functionality is ensured (and bandwidth and useful voltage swing don't
deteriorate catastrophically). Proof-of-concept of the design approach of reference variations matching the
circuits is a main goal of this design ... incommensurable with the selection criteria of the Chipalooza
challenge."

What this changes:

- **A reference is judged by what the pads do with it, not by its own accuracy.** A bandgap current that follows
  the poly resistor is right when the pads' unit cells are degenerated by the same resistor: the voltage across
  every such resistor, and with it the linear range and the headroom, then stays put while the resistor varies
  **[I]**. The Oguey-Aebischer reference follows the transistors instead **[I]**; it is the second way of matching,
  which is why the owner wants both and wants both built from the pads' devices (decision D6).
- **Acceptance moves to the system level.** Corners are applied jointly to reference and pads (same transistor
  corner, same resistor corner, same temperature, same supply). The quantities that must hold are the pads' gain,
  bandwidth, usable swing, stability and quiescent current. The spread of the reference current by itself is
  reported, not limited.
- **The proof of concept is a comparison.** Each of those quantities is evaluated over the joint corners twice:
  with the on-slot reference, and with an ideal constant 5 uA. The approach is shown to work where the spread with
  the on-slot reference is no worse than with the constant current, and the result is reported per quantity even
  where it is worse. This comparison is a deliverable of the integration stage and of the record.
- **The design's own goal ranks above the challenge's selection criteria** where the two pull apart.

Corrected in this file on the same day: the bandgap bullet in section 2 and the trimming row in section 4. The
task files `docs/launch/COMMON_RULES.md`, `G1_test_decks_TASK.md`, `G2_input_pad_TASK.md`, `G2_output_pad_TASK.md` and
`G2_slot_TASK.md` carry the principle and the comparison.

## 7.3 Replica fingers: decided, and layout-driven (owner, 2026-12-01)

On the open point of section 4 (class-AB replicas) the owner decided: "Go for a variant of the PCell with one or
several replica fingers. I think the IHP pad circuits ended up like this, too, by layout driven design: pick what
works for the layout, backannotate schematics and maybe even specs." and added: "Building the replica fingers is
layout driven design. PCells may change again."

Done the same day: PCell `esd_outdrv` in `scripts/pcells/` (README section "Replica legs"). A replica is a whole leg
(two fingers around one drain) whose Via1 array to the pad's Metal2 is left out and whose drain is, by default,
joined to its own gates on Metal1. Connectivity checked by extraction, DRC clean **[V]**. With one replica leg of
each kind in the output pad's block: output stage 222 um NMOS and 600 um PMOS, replicas 74 um and 120 um.

Rule for all sessions that follows from this: where layout and schematic disagree on such a choice, the layout
decides, the schematic is back-annotated, and a specification limit that the layout-driven choice cannot meet is
reported with the numbers and proposed for change, not silently missed.

## 9. Revised stages, tools, reference priority and fallback (owner, 2026-12-01)

The owner corrected sections 5 and 8. His statements, then what replaces what. Where this section and an earlier
one disagree, this section holds.

**Method (as in the IHP run):** "bottom-up layout driven design: After getting schematics and their simulations
to work roughly, move on to layout, to a bottom-up two stage layout design process (agents for MATCHING primitives
with good, maybe overdesigned, guard structures, an agent on top of this that combines primitives and simplifies
them as applicably by stretto techniques borrowed from Baroque composition)". And: "I am convinced that time can be
saved by going to layout primitives early."

**Tools:** "if feasible in time, I would like to use KLayout as primary and Magic as secondary design tools."

**References:** "aim for Oguey-Aebischer as primary bias generator, bandgap as fallback, switch glue logic to
choose between them this time."

**Fallback:** not the standard analog pads. "the slot ships with the non-analog pads selected in the
hand-off-repository for slot 16 (move this choice back into your design environment), electrically, this would be
bias test and characterization structures in the block, as suggested and rejected for IHP slot 7 early versions."

### 9.1 Stages now

| Stage | Sessions | Work | Leaves |
| --- | --- | --- | --- |
| **S Schematics, roughly working** | `g2-input-pad`, `g2-output-pad`, `g2-slot` | Each block works at the typical corner and at the supply extremes; a device table (`DEVICES.md`: every device with type, W, L, fingers, current, and the groups that must match) is pushed as soon as the sizes are plausible, and again whenever they change. Corners, mismatch and the tracking comparison continue while layout runs | device tables; netlists |
| **F Foundations** | `g1-devices`, `g1-pad-devices`, `g1-test-decks`, `g1-klayout-flow` | As before, plus the KLayout flow: DRC, layout-versus-schematic and extraction with KLayout on plain 6 V devices, and the shared generator library the primitive sessions build on | data, pad subcircuits, decks, the flow |
| **L1 Matching primitives** | `l1-pad-primitives`, `l1-mirror-primitives`, `l1-slot-primitives` | Specialists. Each primitive is a **parametric generator**, so it starts from provisional sizes at once and is regenerated when a device table changes. Matching first: common centroid or interdigitated, dummies, identical surroundings, guard structures that may be overdesigned | DRC-clean, schematic-matched primitives with their sizes |
| **L2 Integration, stretto** | one per block: input pad, output pad, slot | Combines the primitives of a block and simplifies where neighbours allow it: guard rings, taps, wells and dummies that two primitives can share are merged, as voices overlap in a stretto **[I]** (my reading of the owner's term). Routing, block-level checks, extraction, the block's deck on the extracted netlist | block layouts |
| **H Harness and hand-off** | 1 | Pad views, slot GDS with top cell `slot_16`, test build, hand-off to `tatzelbrumm/gf180_cm_slot16` (push only with the owner's consent) | delivery |

S, F and L1 start together. L2 starts per block when its primitives exist. There is no blocking review between
them; the coordinator publishes results as they come and the owner can stop or redirect at any time.

### 9.2 Tools

KLayout is the primary tool: layout generation by Python (as the PCells of `scripts/pcells/`), DRC with the PDK deck,
layout-versus-schematic with the PDK's KLayout deck for cells of plain devices, extraction with `kpex`. Magic and
netgen are secondary: cross-checks, and the places where KLayout is known not to work, which today are
layout-versus-schematic of anything containing the pad library's silicide-blocked transistors or substrate diodes
(`docs/PAD_STRUCTURES.md` section 14.2 **[V]**), and the harness's own flow. "If feasible in time" is decided by the
session `g1-klayout-flow` within its first hours: if KLayout layout-versus-schematic does not pass a first
primitive by then, the primitive sessions fall back to Magic and netgen for that check and keep KLayout for the rest.

### 9.3 References

The Oguey-Aebischer reference is the primary bias generator, the bandgap the fallback, selected by glue logic in
the slot. Both in the pads' 6 V devices. The October Oguey-Aebischer port (3.3 V and 6 V variants) fails its supply
rejection limit and its leg matching **[R5]**; under section 7.2 a limit on the reference alone no longer decides,
so the port is re-judged by what the pads do with it, and reworked where that is not enough.

### 9.4 Fallback, replacing fallback 2 of section 8

If neither custom pad circuit is ready, the slot ships with the placeholder pads selected in
`tatzelbrumm/gf180_cm_slot16` (`main` at `0033b25` **[V]**: `gf180_cm_io__asig_in`, a copy of the digital input pad
`gf180mcu_ocd_io__in_c`, and `gf180_cm_io__asig_out`, a copy of the digital bidirectional pad
`gf180mcu_ocd_io__bi_24t`), and the slot carries bias test and characterisation structures: the references, the
bias trees and the replica bias on the analog buses, as the test platform that was proposed and rejected for the
early IHP slot 7 versions **[R6]**. The pad files are now also in this repository:
`layout/klayout/custom_pads/placeholders_from_gf180_cm_slot16/` (byte copies, checksums, README). The placeholders'
digital control inputs are not tied off yet. The owner (2026-12-01): tying them off is "an easy task towards the
very end, as decisions what options and test modes can be implemented in time may get decided on very short
notice." So the tie-offs, and with them the choice of options and test modes, are the last step of stage H and
are kept open until then; the slot's control logic is built so that its mode inputs can be reassigned late.

### 9.5 Timetable now

| Day | Work |
| --- | --- |
| 1 December | S, F and L1 start together (ten sessions). First device tables, the KLayout flow decision, first DRC-clean primitives from provisional sizes |
| 2 December | Sizes consolidate; primitives regenerated and matched against the schematics; L2 integration starts per block |
| 3 December | Block layouts, checks, extraction; slot assembly |
| 4 December | Harness views, test build, hand-off; or the fallback of 9.4 |

### 9.6 Primitive sessions by device kind; a macro library for glue and test logic; the project template (owner, 2026-12-01)

The owner confirmed the reading of stretto in 9.1 and added: for IHP "there were agents for nmos and pmos matched
arrays, probably with shared skills", and: "As for making glue and test logic designable on short notice, select
transmission gates and level shifters from harness infrastructure or others' designs and build a macro library,
bottom-up, following the conventions in sg13cmos5l_chipalooza_analog_project and its counterpart for gf180".

**Found [V]** (GitHub repository search, then read-only clones):

| What | Where | Notes |
| --- | --- | --- |
| The IHP project template | `simi1505/sg13cmos5l_chipalooza_analog_project` (`c72f665`, 2026-08-28) | Solderpad 2.1; this repository's folder layout and Makefiles descend from it |
| Its counterpart for GF180 | `Belal-Elshinnawey/gf180mcu_chipalooza_analog_project` (`7b6e5c6`, 2026-11-20), "Chipalooza template for gf180 submission" | Solderpad 2.1. Not in the harness owner's account. Top cell `slot_<N>` (file `.top_cell`), which is what the harness expects. Makefile targets for KLayout DRC, KLayout layout-versus-schematic (through `sak-lvs.sh -d -k`), KLayout extraction, the Magic equivalents, fill, and `top-schem` / `top-layout SLOT=<N>` that sync the top cell to a slot wrapper's pins. Example macros `inverter`, `counter` |
| Harness infrastructure: switches | `RTimothyEdwards/gf180mcu_ocd_ip__analog_switches` (`c21d8c0`), a submodule of the harness | Apache 2.0. `analog_switch_small`, `analog_switch_med`, `analog_pswitch_small`, `sw_lvl_shift`, gate drives, `power_stage`; schematics and Magic layouts |
| Harness infrastructure: bias and logic | `RTimothyEdwards/gf180mcu_ocd_ip__biasgen` (`96a93f8`), a submodule of the harness | Apache 2.0. `xgate`, `level_shift_5v`, `hv_inv_1`; also a bandgap, a bias generator, and class-AB buffers and folded cascodes in 3.3 V and 5 V versions, with GDS, LEF and CACE |

Checked afterwards through the repository search with forks included, and from the full commit histories **[V]**:
the GF180 template is not a GitHub fork; it was created in `Belal-Elshinnawey`'s account on 2026-11-17 and has four
commits, the first a bulk import named "public". The same account published a sky130 template two days later.
The IHP template was created on 2026-08-25 by Simon Dorrer (20 commits) and has forks, one of them
`tatzelbrumm/sg13cmos5l_chipalooza_analog_project`. That the GF180 template was derived from the IHP one is
suggested by its identical structure and is not recorded in either repository **[I]**.

**What changes:**

- The primitive sessions are cut by device kind, with one shared generator library: `l1-nmos-arrays`,
  `l1-pmos-arrays`, `l1-passives` (poly resistors, MOS capacitors, the bandgap's PNP array), and
  `l1-logic-macros` (below). Eleven sessions then start together.
- **Macro library for glue and test logic** (`l1-logic-macros`): transmission gates, level shifters, inverters and
  the few gates the control needs, taken with their layouts from the two harness libraries above, checked, and
  filed as macros in this repository in the template's form. The slot's control is then composed from these
  macros, so a late decision on options and test modes is a recomposition, not a design.
- **Conventions:** all sessions follow the GF180 template's folder layout, target names and file names for
  macros. The flow session starts from the template's Makefile recipes instead of inventing commands.
- **Top cell name:** the template and the hand-off repository both use `slot_16`. This supports resolving the
  conflict noted in `CLAUDE.md` section 1 in favour of `slot_16` for what the harness reads; the owner decides.

