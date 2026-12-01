# Session padframe-fillers: summary

Feasibility study, not a production change. The full report with assumptions, the pass / fail table, the five answers
and the rerun commands is `REPORT.md` in this folder; the per-pad filler table is `FILLER_INVENTORY.md`; prototype files
are in `prototype/`. Logs: `sudelbuecher/logs/migration/padframe-fillers/` on `sudel_buecher`.

In short: every pad of the harness frame sits between 95 um (left/right) or 127 um (top/bottom) of plain fillers. A wider
custom pad that absorbs one 95 um gap (170 um wide) went through `make config`, `make padframe` and `make wrappers` of the
fork with a one-line template change and no other pad moved; the two custom-pad checks fail only on their hard-coded
75 um. A clean harness change is about 80 to 120 lines (2 to 4 hours) and needs the harness maintainer's acceptance.
A 170 um pad has about 33400 um2 free against 13910 / 12805 um2 needed: the class-AB buffer fits.

No circuit was changed; the three first criteria do not apply.
