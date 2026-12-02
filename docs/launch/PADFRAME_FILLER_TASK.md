# Side quest: absorb pad-frame filler cells into wider custom pads (feasibility)

Session name `padframe-fillers`. Branch `claude/padframe-fillers`. Set by the owner on 2026-12-01, 22:00 UTC, while
the migration sessions are paused. **This is a feasibility study with a report, not a production change.**

## Why

The gutted analog pads `gf180_cm_io__asig_in` / `_out` (75 x 350 um cell, free device zone about 70 x 137 um) are
too small for the amplifiers: the layout integration measured 12805 um2 (input pad) and 13910 um2 (output pad)
against about 8000 um2 free (`docs/migration/coordinator/STATUS.md` on `migration`, 17:58 and 18:08 entries;
`docs/migration/l2-*-pad/FLOORPLAN.md` on the `claude/l2-*-pad` branches). The owner's idea: the harness's pad frame
has 8 to 12 narrow filler cells between pads; if the pad-frame assembly could give a custom pad the width of some of
its neighbouring fillers, a custom analog pad could be wide enough to hold a class-AB buffer amplifier.

## Sources (clone anonymously; read only, except the owner's fork, see Limits)

- The harness fork `https://github.com/tatzelbrumm/gf180mcu_ocd_chipalooza`, branch `custom_padframe` (its
  `custom_pads/README.md`, `handoff/MINESWEEPING_NOTES.md`, `config.txt`, `scripts/gen_padframe_template.tcl` and
  whatever builds the pad frame: `make padframe`, wrappers, `setup_custom.sh`, the pad-frame checks), and upstream
  `https://github.com/RTimothyEdwards/gf180mcu_ocd_chipalooza` for comparison.
- The pad library `$PDK_ROOT/gf180mcuD/libs.ref/gf180mcu_ocd_io/` (filler cells, their widths, the pad pitch rules).
- Slot 15's design `https://gitea.osmocom.org/no2/gf180mcu_no2_chipalooza_3__usb_tests` (its pad structures that sit
  inside the slot today).
- In this repository: `macros/gf180_cm_io/` (gutted pads, room map, harness views), branch `claude/h-harness`
  (`docs/migration/h-harness/SUMMARY.md`: a working scratch test build of the fork, step by step).

## Questions to answer

1. **Filler inventory.** For the pads of slot 16 (`s16_an[0]`, `s16_an[1]`) and slot 15: which filler cells sit on
   each side of each pad in the generated pad frame, their widths, and the resulting maximum custom pad width without
   moving any other pad. Same for every pad position, as a table, so the owner sees where wide pads are possible.
2. **Script changes.** What in the pad-frame assembly must change so that a custom pad can declare a width larger
   than the standard pad and the generator removes the matching fillers on one or both sides: configuration format,
   placement, the abutment / edge checks, the ring continuity (the supply rails Metal3 to Metal5 must run through the
   wider pad), wrappers and slot pin positions, LVS of the pad frame. Name files and functions, estimate the change
   in lines and the risk of breaking other slots.
3. **Prototype, only if cheap (a few hours at most).** On a branch of your own in the owner's fork (see Limits): one wider custom pad (for example the
   gutted `gf180_cm_io__asig_out` widened by the fillers beside it, rails continued) through `make padframe`, the
   wrappers and the pad-frame checks of the fork. Report step by step from the logs. No full-chip DRC.
4. **Slot 15.** Whether the same mechanism lets slot 15's pad structures move from the slot into the pad frame,
   where they belong: what their cells need (width, pins, supplies), which pad positions they would take, and what
   else would have to change.
   **Owner (2026-12-01 22:10): take no more fillers than needed.** If one or three fillers on each side of the pad
   give enough room, absorb only those, not all of them. Give the widths for 1, 2, 3 ... fillers per side and pick
   the smallest number that holds the circuit. **In the scripts the number of absorbed fillers is a selectable
   parameter per custom pad and per side** (owner, 22:12), for example a field in the custom pad's configuration
   line or in `pads.txt`, with the pad cell's width checked against it; not a value hard-coded for slot 16.
5. **What it buys slot 16.** With the widths found in item 1: the free area of a widened gutted pad, against the
   12805 / 13910 um2 above. Does a class-AB buffer amplifier fit then?

## Deliver

`docs/migration/padframe-fillers/REPORT.md` on your branch: a one-paragraph answer first ("how difficult": effort
in hours, risk, who must change what, and whether the harness maintainer must accept it), then the five items with
evidence (command, file). Notes and chat log on `sudel_buecher` as `docs/launch/COMMON_RULES.md` section 4 says.
Tell the coordinator session when the report is pushed.

## Limits

- Budget: the owner's usage quota is shared and nearly exhausted. Work economically: short tool outputs, no
  hours-long runs, no other sessions spawned.
- **The owner's fork `tatzelbrumm/gf180mcu_ocd_chipalooza` may be written (owner, 2026-12-01 22:05)**, as long as
  every change is tracked in git: work on new branches of your own (for example `padframe-fillers/<topic>`, created
  from `custom_padframe`), never force-push, never rewrite or push to existing branches (`main`, `custom_padframe`),
  and list every branch and commit you pushed there in the report. Attach the fork to your session with the
  repository tool (`add_repo`, push access) before pushing.
- Never push to upstream `RTimothyEdwards/gf180mcu_ocd_chipalooza`, slot 15's repository or the hand-off repository
  `tatzelbrumm/gf180_cm_slot16`; the owner pushes there.
- First commands as in `docs/launch/COMMON_RULES.md` section 3 (including `scripts/env/repair_setup.sh` if the
  container's setup failed).

## Owner's requirements for the harness change (2026-12-01 22:25 UTC)

1. **Symmetric:** a wide custom pad absorbs the same number of filler cells on both sides; its bond pad stays
   centred in the wide cell and at its original position. Some fillers stay between neighbouring pads.
2. **One parameter, default unchanged:** the absorbed count per pad is a parameter, and its default (zero, or the
   parameter absent) reproduces Tim's pad frame **byte for byte**. A run of the patched scripts on the unmodified
   `config.txt` must generate exactly the files the original scripts generate: show it with a diff.
3. **Easy to pull for Tim:** the change lives on a branch of the owner's fork that starts from **upstream
   `RTimothyEdwards/gf180mcu_ocd_chipalooza` `main`** (not from `custom_padframe`), contains only the generic script
   changes and the generic rails-only filler cells (no slot 16 or project-specific files), in small commits with
   clear messages, so that Tim can `git pull` or cherry-pick it into his harness with minimal pain. A second branch on
   top of `custom_padframe` may then apply it to the owner's custom pad setup. Describe both in the note for Tim.
4. **Whole filler stripes only (owner, 22:30):** a wide pad substitutes entire filler cells (the frame's own filler
   stripes); no interpolated widths, no new filler cells of odd width. The parameter is a count of whole stripes,
   the same on both sides, and the wide pad cell is the pad plus that many rails-only copies of the stripe on each
   side.
5. **Pushing to the fork:** the coordinator session can push to `tatzelbrumm/gf180mcu_ocd_chipalooza` (this
   session's push was refused). Deliver the commits as `git format-patch` files on your branch in this repository,
   one directory per fork branch, and say which upstream / fork commit each series applies to; the coordinator
   applies them with `git am` and pushes.
6. **Power buses by abutment (owner, 22:35):** the pad-frame supply buses stay continuous **by abutment** only: the
   rails-only stripes of a wide pad abut the pad and the remaining fillers exactly as the PDK fillers do; no extra
   routing or straps between cells. Check it (extraction of the frame segment around each wide pad: one net per bus).
7. **Slot 15's filler cells with kinks in the buses (owner, 22:35):** find the filler / ring-break cells next to slot
   15's pads whose buses kink or break (for example `brk5`), say why the harness puts them there (which supply domain
   they separate, from `config.txt` and the template), and whether they are actually necessary; if not, what removing
   or moving them would change. Report with the evidence, change nothing for slot 15 without the owner.
   **Ring breaks stay (owner, 22:38):** a ring break (`brk5` and the like) separates supply domains on purpose and
   cannot be replaced by fillers. Classify each cell as ring break or plain filler; leave ring breaks where they are,
   and make the script refuse any absorption that would remove or bridge one.
8. **Two counts, no overlap (owner, 22:45):** the parameter stays two counts per pad, left and right (whole stripes);
   slot 16 uses the symmetric 4,4. `parse_config.py` checks every filler run between neighbouring pads: the stripes
   taken from it by both pads together must not exceed the run (no overlap between separate pads), and a run with a
   ring break is not absorbed into at all; on violation `make config` stops with a message naming both pads and the
   run. Shown with an overlapping test config. The asymmetric commits are kept in the delivered history.
