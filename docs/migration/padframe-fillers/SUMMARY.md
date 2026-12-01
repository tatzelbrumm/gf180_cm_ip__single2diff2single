# Session padframe-fillers: summary

Feasibility study, then the harness change. Full report: `REPORT.md` (section 6 is the final state); per-pad filler
table `FILLER_INVENTORY.md`; the final change as bundles and `git format-patch` directories in `fork_patches/`, new commits on the two
fork heads the coordinator pushed (`wide-custom-pads` `5405869`, `wide-custom-pads-cm` `dc0a6f0`). Logs: `sudelbuecher/logs/migration/padframe-fillers/` on `sudel_buecher`.

- `absorb=<lo>,<hi>` on a custom pad's `config.txt` line: the pad takes whole `fill10` cells on each side (bond pad in
  place, no other pad moves, fill5 always stays). `make config` refuses overlapping runs, any absorption from a ring
  break (`brk5`) and a cell whose box does not match. Without the field the generated files are byte-identical (`cmp`).
- Generic branch (from upstream `main`) and owner's branch (on `custom_padframe`, slot 16 at `absorb=4,4`, 155 um),
  tested through config / padframe / wrappers, both custom-pad checks and a Magic extraction of the frame segment (one
  net per supply bus). The rails-only cell is generated from the PDK; `make_wide_pad.py` instances the pad (XOR 0 on
  mask layers). First asymmetric version kept as history.
- Slot 16 at 4,4: about 28000 um2 free per pad (2x the need); 36.42 um arrays need `4,5`/`5,4` or a relaxed inner margin.
- No ring break next to slot 15; the two `brk5` separate the housekeeping (bottom) and project supply domains and stay.

No circuit was changed; the three first criteria do not apply.
