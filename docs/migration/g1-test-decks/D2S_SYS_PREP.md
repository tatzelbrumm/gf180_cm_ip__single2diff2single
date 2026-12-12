# Output-pad deck: prepared for the DUT d2s_sys (owner decision 2026-12-03 11:45 UTC)

The output pad is split like the input pad: pad part + `d2s_slot`, with the wrapper `d2s_sys` and the same 11 deck pins
(`DVDD DVSS VDD VSS pad vinp vinn vref iref en_3v3 en_3v3_b`). The deck runs once g2-output-pad's sheets are accepted.

## What is ready (scripts/acceptance/run_deck.py)

- `--design-top` / `design_top.txt`, as used for s2d_sys (a2e958fc):
  - netlists `d2s_sys.sch` the way CACE does;
  - renames the wrapper to `gf180mcu_IOPadDiff2Single` (the pad-part subckt of that name becomes `..._part`);
  - checks the pin order.
- **New:** `design_top.conditions.yaml` next to the deck: condition defaults for the design-top run only.
- **New:** before CACE starts, every condition whose value is an ngspice device vector `@<t>.xdut.<path>[..]` is checked
  against the netlist, following its `.include` files. Each path element must be an X instance, and the path must end in
  a PDK device subcircuit. A wrong path stops the run at once, instead of failing after hours.

**Why it matters here:** the deck's output-stage probes default to `probe_ip = @m.xdut.xpad.xmp0.m0[id]` and
`probe_in = @m.xdut.xpad.xmn0.m0[id]` (with `probe_kp` 10, `probe_kn` 6). Behind a wrapper, these paths gain a level.

**Dry test** (no CACE; a throwaway `d2s_sys.sch` wrapping today's unsplit pad as `Xpad`, removed after the test):
- The wrapper netlist was renamed and had the right pins.
- The deck defaults were rejected: "no instance 'xmp0' in subckt gf180mcu_iopaddiff2single__part".
- `@m.xdut.xpad.xpad.xmp0.m0[id]` and `@m.xdut.xpad.xpad.xmn0.m0[id]` resolved.

## To activate (after g2-output-pad's sheets are accepted)

1. Merge `migration`, then write `macros/gf180mcu_IOPadDiff2Single/verification/acceptance/design_top.txt` with the line
   `d2s_sys`.
2. Write `design_top.conditions.yaml` there with `probe_ip`, `probe_in` and, if the finger counts change, `probe_kp` /
   `probe_kn`. The paths come from the accepted sheets' instance names (wrapper instance -> pad part -> pad cell ->
   output devices). The check above confirms them before the run.
3. Run `python3 scripts/acceptance/run_deck.py macros/gf180mcu_IOPadDiff2Single/verification/acceptance/gf180mcu_IOPadDiff2Single.yaml --model design -j 4`,
   then compare row by row with the last unsplit design result. Limits stay unchanged.

Not done now: `design_top.txt` is not written yet. Without `d2s_sys.sch`, it would stop today's `--model design` runs of
the output pad.
