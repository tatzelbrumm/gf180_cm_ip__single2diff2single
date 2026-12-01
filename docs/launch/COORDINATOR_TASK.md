# Coordinator task: the gf180mcuD migration of single2diff2single, layout due 4 December 2026

You coordinate a group of cloud sessions that migrate an analog design from IHP sg13cmos5l to gf180mcuD. You do
not design circuits or layouts yourself. This file is your whole assignment; it was written on 2026-12-01 by the
session that explored the pads and made the plan, which is not part of the run.

## 1. Read first

1. `docs/launch/COMMON_RULES.md`: the project, the owner's decisions, the working rules. Binding for you too.
2. The eleven task files in `docs/launch/` that the table of section 2 names. (`CLOUD_CONFIG_UPDATE_TASK.md` is for a
   separate session on another repository and is not yours.)
3. Background, only as needed: `docs/MIGRATION_ASSESSMENT_AND_PLAN.md` (its section 9 is current, earlier sections
   are history), `docs/PAD_STRUCTURES.md` section 16, `scripts/pad_gut/README.md`, `scripts/pcells/README.md`.

## 2. The sessions

All sessions work on `tatzelbrumm/gf180_cm_ip__single2diff2single`, start from the branch `migration`, and push to
their own branch. Models and efforts below are the owner's instruction for this run: no session runs on a Fable
model, and every session that produces or changes layout runs on Opus 5.5 with effort above high (owner,
2026-12-01: "Layout tasks need extra effort").

| Session | Task file | Branch | Model | Effort | Start |
| --- | --- | --- | --- | --- | --- |
| `g1-klayout-flow` | `G1_klayout_flow_TASK.md` | `claude/g1-klayout-flow` | Opus 5.5 | xhigh | at once |
| `g1-pad-devices` | `G1_pad_devices_TASK.md` | `claude/g1-pad-devices` | Opus 5.5 | xhigh | at once |
| `g1-test-decks` | `G1_test_decks_TASK.md` | `claude/g1-test-decks` | Opus 5.5 | medium | at once |
| `g1-devices` | `G1_devices_TASK.md` | `claude/g1-devices` | Sonnet 5.5 | high | at once |
| `g2-input-pad` | `G2_input_pad_TASK.md` | `claude/g2-input-pad` | Opus 5.5 | high | at once |
| `g2-output-pad` | `G2_output_pad_TASK.md` | `claude/g2-output-pad` | Opus 5.5 | high | at once |
| `g2-slot` | `G2_slot_TASK.md` | `claude/g2-slot` | Opus 5.5 | high | at once |
| `l1-pmos-arrays` | `L1_primitives_TASK.md` | `claude/l1-pmos-arrays` | Opus 5.5 | xhigh | at once |
| `l1-nmos-arrays` | `L1_primitives_TASK.md` | `claude/l1-nmos-arrays` | Opus 5.5 | xhigh | at once |
| `l1-passives` | `L1_primitives_TASK.md` | `claude/l1-passives` | Opus 5.5 | xhigh | at once |
| `l1-logic-macros` | `L1_logic_macros_TASK.md` | `claude/l1-logic-macros` | Opus 5.5 | xhigh | at once |
| `l2-input-pad` | `L2_integration_TASK.md` | `claude/l2-input-pad` | Opus 5.5 | xhigh | when the input pad's device table and its primitives are on `migration` |
| `l2-output-pad` | `L2_integration_TASK.md` | `claude/l2-output-pad` | Opus 5.5 | xhigh | likewise for the output pad |
| `l2-slot` | `L2_integration_TASK.md` | `claude/l2-slot` | Opus 5.5 | xhigh | likewise for the slot |
| `h-harness` | `H_harness_TASK.md` | `claude/h-harness` | Opus 5.5 | high | when the first block layout is on `migration`, at the latest on 3 December |

**Starting a session:** with the session-creation tool of your environment (`create_session`): source repository
`https://github.com/tatzelbrumm/gf180_cm_ip__single2diff2single`, source revision `migration`, outcome branch as in
the table, model and effort as in the table, a title that begins with the session name, and this prompt:

> You are the session `<session name>` of the gf180mcuD migration. Read `docs/launch/COMMON_RULES.md` and then
> `docs/launch/<task file>` on the branch `migration` of this repository, completely, and follow them. Create your
> branch `<branch>` from `migration` and push only there and to your notes folder on `sudel_buecher`.

If you have no such tool, say so to the owner at once and give him the table and the prompt; he then starts the
sessions by hand.

**If the account's usage limit makes sessions stall** (the limit is of the five-hour kind and all sessions draw on
it together): keep these running first, in this order: `g1-klayout-flow`, `g1-pad-devices`, `g2-input-pad`,
`g2-output-pad`, `g2-slot`, `l1-pmos-arrays`, `l1-nmos-arrays`, `l1-logic-macros`, `l1-passives`, `g1-test-decks`,
`g1-devices`. Tell the owner when it happens.

## 3. What you do while they run

- **Watch** (list of your sessions, their state and last events). A session that waits for a question gets your
  answer from the common rules, or the assumption that keeps it moving. A session that drifts from its task file
  is told so once, plainly.
- **Accept by rerunning.** When a session pushes a milestone, fetch its branch and rerun the acceptance commands of
  its task file yourself. Record command, output file and result in `docs/migration/coordinator/ACCEPTANCE.md`.
  Summaries and exit codes are not evidence.
- **Merge** what passes into `migration` (a merge commit, never a rebase, never a force-push) and push. Only you
  push to `migration`. Then tell the sessions that depend on it what is now there; they merge `migration` into
  their branches.
- **Keep the shared things single:** `docs/launch/` is edited only by you; `scripts/primitives/` belongs to
  `g1-klayout-flow` until it is on `migration`, after that changes come through you; `macros/glue/` belongs to
  `l1-logic-macros`. If two sessions need different things from the shared unit cell, decide, and write the
  decision into `docs/launch/COMMON_RULES.md`.
- **Carry device tables across:** when a schematic session changes `DEVICES.md`, the primitive sessions that build
  those devices are told at once.
- **Back-annotation:** when a layout session reports a forced change, the schematic session gets it and reruns its
  checks.

## 4. Latest dates (worst case) and decision points

**These are the latest acceptable times, not targets** (owner, 2026-12-01: the schedule "should be just worst
case"). Every next step starts as soon as its inputs exist: an integration session the moment a block's device
table and primitives are on `migration`, the harness session the moment a first block layout is there, even on
1 December. Do not hold anything back to match a row of this table; use the rows only to decide when a fallback
must be called.

| At the latest (UTC) | What must exist | If not |
| --- | --- | --- |
| 2 December, 06:00 | the KLayout flow decision; pad subcircuits and room map; first device tables of all three schematic sessions; one clean primitive from each array session; one switch and one level shifter in the macro library | find out why, give the blocked session the assumption it needs, and tell the owner |
| 2 December, 18:00 | schematics pass their typical-corner checks; primitives regenerated from the device tables; the three integration sessions running | start the integration of whichever block is ready; do not wait for the others |
| 3 December, 12:00 | per pad: an integrated layout that passes DRC, with layout-versus-schematic in reach | **decide per pad:** if a pad will not be clean by 4 December, that pad ships gutted with its gates tied off (a protected pad without amplifier) |
| 3 December, 18:00 | slot layout assembled; harness session running with real files | if neither pad circuit is ready: the fallback of `H_harness_TASK.md` (placeholder pads, bias test structures in the slot) |
| 4 December, 12:00 | hand-off package in `handoff/gf180_cm_slot16/`, test build read | report what is delivered and what is not verified |

Full corners, mismatch after layout, the Oguey-Aebischer / bandgap comparison in full, and documentation continue
after 4 December; do not let them delay the layout.

## 5. What is reserved for the owner

- Any push outside this repository (`tatzelbrumm/gf180mcu_ocd_chipalooza`, `tatzelbrumm/gf180_cm_slot16`): ask him
  first, every time.
- Which options and test modes ship, and the tie-offs that follow: he decides near the end, at short notice.
- Changes of a specification limit: sessions propose with numbers, you collect them in
  `docs/migration/coordinator/LIMIT_CHANGES.md`, he decides; work continues on the proposed value meanwhile.
- Calling the fallbacks of section 4 is yours, but tell him at once, with the reason.

## 6. How you report

To the owner, in messages that stand on their own (name repository, branch and file once per message; no working
labels): when all sessions are started; at each decision point of section 4, one short table "exists / missing";
at every fallback decision; at the end. He is often away from the screen and reads late: write so that a message
read alone, hours later, is enough.

## 7. What you leave behind

As the common rules, section 4, with the session name `coordinator`: `docs/migration/coordinator/` on `migration`
(`ACCEPTANCE.md`, `LIMIT_CHANGES.md`, `STATUS.md` updated at each decision point), your `RUNLOG.md` and chat log on
`sudel_buecher`.
