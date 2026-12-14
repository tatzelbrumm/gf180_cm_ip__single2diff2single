# RUNLOG g1-devices (gf180mcuD migration)

Session `g1-devices`, branch `claude/g1-devices`. Cited outputs: `probes/` (spec tables and manual page copied from
`google/gf180mcu-pdk` commit `de3240d7529a6970437ac3344820aaae7839f215`, ngspice probe netlists and their outputs, log of the final `run_all.sh`).

## 2026-12-01

- Read `docs/launch/COMMON_RULES.md` and `G1_devices_TASK.md` on `migration` (`18a380e`), merged `migration` into `claude/g1-devices`.
- First probe of the model: `.op` of `nfet_06v0` works with `.include design.ngspice` + `.lib sm141064.ngspice typical`. `@m.x1.m0[id|gm|gds|vth|vdsat|gmbs|cgg|cgd]` are
  available, but only if they are `save`d before a `.dc` sweep (without `save` they stay at the last operating-point value).
- Failure: template comment line carried the placeholders `@HEADER@ ...`; the replacement injected the netlist into a comment and a stray device line broke the PMOS run
  (`Undefined parameter [var_vth]`). Fixed by removing placeholder names from comment lines.
- Item 1: `run_mos.py`, 120 runs in 21 s, pushed (`579d44d`) as the first table. A "Vds at 95 % of Id" knee was dropped because it measured the output conductance, not the
  saturation voltage; replaced by the gm/gds half-gain Vds.
- Item 2: cloned `google/gf180mcu-pdk` sparse (`docs/`), found the 6 V limits in `drm_14_1.rst` and the spec tables in `docs/analog/spice/elec_specs/tables_clear/`. Cross-check
  of the models against the table (`run_limits_check.py`): all five corners inside the spec.
- Probe `/var/tmp/t3.cir` (copy in `probes/t3.cir`, output `t3.out`): in this ngspice build W is the total width and `nf` only splits it; 296 um of NMOS must be several instances
  (bin limit 100 um). The `_dss` subcircuit does not pass `m` to its resistors (read, line 37039 ff.).
- Item 3: first version used bare devices with `ad = as = 0`; the drain capacitance came out 8 times too small against `dss` (the junction sits in the `nplus_u_m2` resistor
  models). Changed the comparison to `dss`, `plain`, `plainR` (series R and AD/PD/AS/PS). Runtime 2.5 min with a 0.05 V gate grid, 1.3 min with 0.1 V.
- Item 4: `cap_*` subcircuit is a behavioural `C = f(V(1,2))`. AC and transient current both follow the expression (`probes/t5.out`). The pin order is gate, bulk (xschem `@pinlist`,
  symbol pins defined G first); the first guess from pin numbers was reversed and was rejected because it contradicts the tanh polarity (inversion for Vg > Vb).
  The first "best offset" column was misleading (it picked the low-C state); replaced by a window table.
- Item 5: model has no voltage coefficient and no mismatch for `ppolyf_u_1k` (read). Body target length first computed without the model's own `r_temp` at 27 C (TNOM 25 C):
  150 kOhm came out 149.7 kOhm; corrected by using the simulated Rsh and head values.
- Item 6: `reset` redraws the random numbers; `.option seed` freezes them (all runs identical); `set rndseed` was not honoured (results differed between runs); `setseed N` in the control
  section gives a reproducible set. `.param sw_stat_mismatch=1` before the `.include design.ngspice` is overridden (`probes/t7.out`). A first loop that sourced its own netlist recursed
  forever and was killed (the netlist is not kept).
- Summary written: `docs/migration/g1-devices/SUMMARY.md` on the branch. A full `run_all.sh` rerun (`probes/runall.log`) changed no CSV except the mismatch table (seed, then fixed) and the moscap
  table (my own edit); after the fixes a second mismatch run gave identical values.

## 2026-12-04

- Coordinator relayed the owner's request: export the running log and chat log through now. Chat log re-exported with `export_chatlog.py` (header names no model; model identifiers
  in the verbatim shell commands, such as the commit attribution lines, were replaced by `Claude` / `<model>`; no personal address occurs in it; no reasoning trace). The file name keeps the
  model family as the request prescribes; its README entry from 2026-12-01 stays valid.
- Nothing changed in the design branch `claude/g1-devices` since `770d714`.
- Not done, on purpose: the coordinator's earlier message (2026-12-01) asked to run `scripts/env/repair_setup.sh`; this session needs only ngspice, so the script was not run.

## 2026-12-14

- Coordinator relayed the owner's request (handover to Tim done, harness frozen): bring the running log and chat log up to date through the handover. No design work, no new runs.
- Design branch frozen as `handover/slot16-d5da800/g1-devices` in `tatzelbrumm/gf180_cm_ip__single2diff2single`, commit `770d714ae1a9` (same as `claude/g1-devices`, checked with `git ls-remote`).
- Chat log re-exported with `export_chatlog.py` (no model named in the header, model identifiers redacted, no reasoning trace); no subagents were used in this session, so there are no subagent transcripts.
- README index not edited (the coordinator updates it).
- frozen at handover/slot16-d5da800/g1-devices
