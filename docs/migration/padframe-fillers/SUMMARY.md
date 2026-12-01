# Session padframe-fillers: summary

Feasibility study, then the harness change. Full report: `REPORT.md` (section 6 is the final state); per-pad filler
table `FILLER_INVENTORY.md`; the change for the fork in `fork_patches/` (git bundles and patch series; not pushed,
because push access to the fork was refused in this session). Logs: `sudelbuecher/logs/migration/padframe-fillers/`
on `sudel_buecher`.

- Every pad of the harness frame stands between runs of filler cells (95 um on the left and right edges).
- `absorb=<n>` on a custom pad's `config.txt` line: the pad takes `n` fill10 on each side (75 + 20 n um, bond pad
  centred and in place, fill5 always stays, no other pad moves), width checked against the cell. Without the field the
  generated files are byte-identical to the original scripts' (`cmp`, on upstream `main` and on `custom_padframe`).
- Branch `wide-custom-pads` from upstream `main`: generic only (rails-only fill10 cell, `wide_pads.py` + hooks,
  config comment, note for the maintainer). Branch `wide-custom-pads-cm` on `custom_padframe`: plus the custom-pad
  checks, `make_wide_pad.py`, slot 16's placeholder pads at `absorb=3`, tested through config / padframe / wrappers
  and both checks.
- Slot 16: `absorb=3` (135 um), 22468 um2 free, 1.62x the output pad's 13910 um2 before routing (margin used 30 %).
- Slot 15's transmitter cells do not fit whole in the symmetric scheme.

No circuit was changed; the three first criteria do not apply.
