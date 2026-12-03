# Retired primitives

Files of these cells stay here for reference. The generator no longer builds them (`nmos_arrays.PRIMITIVES`), and
`run_nmos.py all` no longer checks them.

| Cell | Retired | Replaced by | Why |
| --- | --- | --- | --- |
| `nmirror_rb_slot` | 2026-12-03 (coordinator accepted `nmirror_tree_rb` at 6a567e6a) | `nmirror_tree_rb` | owner decision 3: SF separate from NI; l2-slot places SF as a single transistor |

The last checked state of `nmirror_rb_slot` (one-row ring, gate line `ni`, 21.08 x 12.64 um, all checks PASS) is at
commit 6a567e6a.
