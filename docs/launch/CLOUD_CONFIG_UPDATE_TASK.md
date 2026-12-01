# Task for a session on `tatzelbrumm/claude-cloud-config`: take in the proposals collected in the pad session

This file is the prompt for a separate cloud session whose repository is `tatzelbrumm/claude-cloud-config`. It is
kept in `tatzelbrumm/gf180_cm_ip__single2diff2single` (branch `pad_esd_exploration`, `docs/launch/`) because the
session that wrote it may not push to `tatzelbrumm/claude-cloud-config`.

## What to do

Read `CLAUDE.md` and `README.md` of `tatzelbrumm/claude-cloud-config` first and follow them (edit `parts/`, run
`./make-setup.sh all`, commit parts and generated scripts together, never edit a generated `setup-*.sh` by hand;
records go to that repository's `sudel_buecher` branch).

Then clone `https://github.com/tatzelbrumm/gf180_cm_ip__single2diff2single` anonymously, read only, and read on its
branch `pad_esd_exploration` the file `docs/PROPOSALS_FOR_CLAUDE_CLOUD_CONFIG.md` (proposals P1 to P9, each with
its reason, a draft and its sources). Take the proposals into `tatzelbrumm/claude-cloud-config` in this order:

| Order | Proposal | What | Care needed |
| --- | --- | --- | --- |
| 1 | P9 | the writing rule "Messages stand on their own" into `CLAUDE.md` | text only |
| 2 | P8 items 2 and 3, P6 | `USER=root` for the gf180mcuD environment; README notes on the PCell library that does not load and on the network hosts | the variable is an environment setting, so document it in the README's list of variables; do not try to set it from the setup script unless that demonstrably reaches a session's shell |
| 3 | README corrections found on 2026-12-01 | the tool table says magic 8.3.685 and netgen 1.5.324, the gf180mcuD part builds 8.3.706 and 1.5.332; the README names `STD_CELL_LIBRARY=gf180mcu_fd_sc_mcu7t5v0`, the gf180mcuD part sets `gf180mcu_as_sc_mcu7t3v3` | check each against `parts/` and `/foss/setup.log` before changing the text |
| 4 | P1 to P4, P8 item 4 | the reference pages under `reference/` | every fact is re-checked against the installed PDK before it is written; each page states the commits it was read from |
| 5 | P5, P7 | inspection tools and the session check | each tool runs once on a real file; its output is filed |
| 6 | P8 item 1 | `docopt` for the PDK's `run_lvs.py` | `pip install --break-system-packages docopt-ng` was tried in a gf180mcuD session on 2026-12-01: `run_lvs.py --help` then works. Add it to the gf180mcuD part; check that the setup script stays within its time |
| 7 | found 2026-12-01 | `gdsfill` is not installed; the GF180 project template's `gds-fill` targets call it | find out how IIC-OSIC-TOOLS provides it and whether it fits the time limit; otherwise document it as absent |

## Limits

- **Do not change tool versions, PDK commits or the order of the setup steps.** A design run on gf180mcuD with a
  deadline of 4 December 2026 uses this environment.
- **Any change to `parts/` must leave the generated `setup-gf180mcuD.sh` working and fast.** The environment is
  cached only if the script finishes in about five minutes (README). Run the regenerated script in the session's
  container, file its `/foss/setup.log`, and state its run time and whether it ended with `SETUP_DONE`.
- **Work on a branch `claude/proposals-2026-12`, not on `main`** (if this session was started earlier with another
  working branch, such as `multi-pdk`, use that branch and say so). The owner merges.
- **You cannot change the environment's settings.** The owner pastes a new setup script himself; say in your
  summary whether the script changed at all, so he knows whether there is anything to paste.

## What to leave behind

A summary on the branch (`notes/` on `sudel_buecher`, per that repository's rules): per proposal taken in, not
taken in or changed, with the reason; the run time of the regenerated script; what the owner has to do by hand.
