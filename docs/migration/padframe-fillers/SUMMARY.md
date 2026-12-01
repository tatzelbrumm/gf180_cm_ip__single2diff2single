# Session padframe-fillers: summary

Feasibility study with a working harness change. Full report (assumptions, pass / fail, the five answers, fork commits,
rerun commands): `REPORT.md` in this folder; per-pad filler table `FILLER_INVENTORY.md`; first prototype in `prototype/`;
the harness change as `git format-patch` files in `fork_patches/` (not pushed: push access to the fork was refused in
this session). Logs: `sudelbuecher/logs/migration/padframe-fillers/` on `sudel_buecher`.

In short: every pad of the harness frame stands between plain runs of 10 um filler stripes (9 per run on the left and right
sides). A config field `absorb=<lo>,<hi>` per custom pad (stripes per side, checked against the cell's width) lets the
generator shorten the runs beside it; no other pad and no bond pad moves, and without the field the frame is unchanged.
Tested through `make config padframe wrappers` and both custom-pad checks. Needs the harness maintainer's acceptance.
Recommended for slot 16: `absorb=0,6` (135 um), about 23600 um2 free, 1.7x the output pad's 13910 um2, one 56 um strip.

No circuit was changed; the three first criteria do not apply.
