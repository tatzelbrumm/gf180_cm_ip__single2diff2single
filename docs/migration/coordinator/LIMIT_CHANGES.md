# Proposed specification limit changes (for the owner's decision)

Sessions propose with numbers; work continues on the proposed value until the owner decides.

| Date (UTC) | Session | Limit | IHP / current value | Proposed | Evidence (command, file) | Owner's decision |
| --- | --- | --- | --- | --- | --- | --- |
| 2026-12-01 17:25 | `g2-output-pad` | `vref` of the output pad at DVDD 3.0 V (acceptance deck) | 1.65 V (IHP range scaled; `docs/SPEC.md` "proposed") | inside the input-pair window, about 0.6 to 1.3 V (tt); corner-checked window per supply to follow | session's message 17:22; `docs/migration/g2-output-pad/DEVICES.md` @ `75c3dfb` | pending |
| 2026-12-01 17:25 | `g2-output-pad` / `g2-slot` | `vcm` (input pad output common mode = output pad input common mode) at 3.0 V | slot replica 1.2 to 1.6 V | to be agreed inside both pads' windows over corners (output pad 0.6 to 1.3 V tt at 3.0 V) | sessions' messages 17:17 to 17:22 | pending |
| 2026-12-01 17:25 | `g2-input-pad` | input offset under mismatch (IHP +-20 mV) | kept | sinks stay L 6 um; L 4 um would give sigma 10.4 mV, 100 seeds -30.4 to +23.7 mV (`scripts/sim/mc.py`) | message 17:19, DEVICES.md v4 @ `57651a3` | no change needed |
