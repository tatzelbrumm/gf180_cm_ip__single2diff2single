crit3 after the input pad split (2026-12-03): python3 crit3.py run once on claude/g2-slot 2289080c (+ g1-test-decks' patch,
1e44b227), decks in parallel by scripts/g2slot/crit3_par.py (crit3.deck() / simlib.run_deck() over crit3's own loop) (G2_JOBS=4,
G2_TIMEOUT=3000; same rows, print format and json as crit3.py). 72 / 72 decks, 2461 s. Before: ../crit3.txt (pre-split).
Ring 5.0 V; each net forced through 1 kOhm to -0.5 / 5.5 V (buses also 3.3 V); slot powered (on) or unpowered (off).
Nets: ir0 / en0 / en0b of the input pad are slot-internal now and replaced by the new core-edge nets vbp0 / x0 / y0.
