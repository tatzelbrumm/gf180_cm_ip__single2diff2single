# Retired primitives

Files of these cells stay here for reference. The generator no longer builds them (`nmos_arrays.PRIMITIVES`), and
`run_nmos.py all` no longer checks them.

| Cell | Retired | Replaced by | Why |
| --- | --- | --- | --- |
| `bg_nsmall_slot` | 2026-12-09 (owner's second review: "lining up transistors of different width in an array makes no sense. Needs to be broken up") | single transistors placed by the l2 stage: MS2 (10 / 1), SKS (1 / 1), MS3 (0.5 / 2) | no two devices of the same size and gate are left to share a line |

Back in the build since 2026-12-09:

| Cell | Was retired | Now |
| --- | --- | --- |
| `nmirror_rb_slot` | 2026-12-03 (coordinator accepted `nmirror_tree_rb` at 6a567e6a; owner decision 3: SF separate from NI) | rebuilt after the owner's review of 9 Dec, which gave it layout instructions (SF at the array ends inside the dummies, dummies as narrow as SF, via strips over the full contact lines). Whether the slot uses it or `nmirror_tree_rb` (+ SF placed by l2) is the owner's call |
