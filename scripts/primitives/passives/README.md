# scripts/primitives/passives: generators of the passive primitives (session `l1-passives`)

Python on the KLayout module (`klayout.db`, 0.30.12), no KLayout window. Written before the shared library of the
session `g1-klayout-flow` existed, so it carries its own small helpers (`geom.py`); meant to be folded into that library
later. Import as package `passives` with `PYTHONPATH=scripts/primitives`.

| File | What |
| --- | --- |
| `layers.py` | GDS layer numbers (from `gf180mcu.lyp`) and every design-rule number used, each with the rule it comes from; model constants of `ppolyf_u_1k` |
| `geom.py` | um-to-dbu snapping, boxes, centred cut arrays, Via1, p+ guard ring with sides that can be left open |
| `rstripes.py` | engine for matched rows of `ppolyf_u_1k(_6p0)` stripes: stripes, heads, merged implants, Metal1 U-turns, Metal2 channel tracks (left-edge packing), Metal2 pins across the ring, dummies tied to the ring; reference netlist |
| `deg_r.py` | degeneration resistor array of the unit cell (`deg_r6`, `deg_r4`): common-centroid pattern of U units x S stripes |
| `checks.py` | Magic DRC, Magic + netgen LVS, PDK KLayout DRC deck, PDK KLayout LVS runner; `summary.json` |
| `render.py` | PNG picture with the PDK layer colours |
| `run_all.sh` | generate + check + draw every primitive (or the ones named) |

Run everything from the repository root: `source .designinit && bash scripts/primitives/passives/run_all.sh`.

One generator by hand, e.g. a 6-unit array of 200 kOhm units in 6 stripes of 1.2 um:
`PYTHONPATH=scripts/primitives python3 -m passives.deg_r --units 6 --segs 6 --r-unit 200e3 --w 1.2 --out macros/passives --name deg_r6_test`

Environment notes (2026-12-01): `export USER=root` (the PDK's KLayout PCell library and `run_lvs.py` need it),
`pip install --break-system-packages docopt-ng` (for `run_lvs.py`). The KLayout binary, Tcl/Tk for Magic and netgen,
Magic 8.3.706 and netgen 1.5.332 come from the environment's setup script; in a container where its apt step failed
they are missing (see `docs/migration/l1-passives/SUMMARY.md`).
