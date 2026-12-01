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

Not yet started (start condition in `COORDINATOR_TASK.md` section 2): `l2-input-pad`, `l2-output-pad`, `l2-slot`,
`h-harness`.

Owner changes to the launch files right after the start (on `migration`, sessions informed by message):

- `1bed62f`: slot references, distribution and replica bias laid out under the `papst_text` art of
  `tatzelbrumm/gf180_cm_slot16` `final/gds/slot_16.gds` (box (232.0, 187.7) to (687.25, 225.05) um, 455.25 x 37.35 um).
- `d9d9435`, `6563145`: low interconnect layers are a guideline for the bottom-up layout sessions, not a fixed rule.
- `70f1a1b`, `18a380e`: every slot circuit that fits goes under `papst_text`, no Metal4/Metal5, if possible no Metal3; metal-stack capacitors excepted and outside the box. Metal4 under `papst_text` is a shield over the circuits, drawn by `l2-slot`, tied to their ground
  (which ground: coordinator's assumption, `l2-slot` states its choice).

## 2026-12-01 15:30 UTC: decisions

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

## 2026-12-01 17:10 UTC: usage limit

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
