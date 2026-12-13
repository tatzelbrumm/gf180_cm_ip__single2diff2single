# Provenance of `std_mux4_2`

`gf180mcu_as_sc_mcu7t3v3__mux4_2` and `gf180mcu_as_sc_mcu7t3v3__tap_2`, unchanged, from the PDK installed at `/foss/pdks/gf180mcuD` (open_pdks; the Avalon Semiconductor 3.3 V standard cell library, Apache-2.0). Composed by `macros/glue/scripts/make_std_macro.py`: tap_2 at x = 0, the gate at x = 1.12 um.

| PDK file | sha256 |
| --- | --- |
| `libs.ref/gf180mcu_as_sc_mcu7t3v3/gds/gf180mcu_as_sc_mcu7t3v3.gds` | `728d0be728fe55240172ddb1da2ef8ea1dadd8a7e2ec92e9df61723ea60290be` |
| `libs.ref/gf180mcu_as_sc_mcu7t3v3/xschem/mux4_2.sym` | `0af785342b7397bd42bb30533ad890b475d906fe496fba8c23649446c2bf5beb` |
| `libs.ref/gf180mcu_as_sc_mcu7t3v3/xschem/tap_2.sym` | `33c829348273f4987fcbdc8fbc11a2769acc48f96e58ba4806aa4fdeb0feec99` |
| `libs.ref/gf180mcu_as_sc_mcu7t3v3/spice/gf180mcu_as_sc_mcu7t3v3.spice` | `28a99c61c2958b734a75225326d4e046f8d0de6e20b6e5b49e5158de7110feba` |
| (generated) `layout/std_mux4_2.gds` | `0564d5e1ceba1adaa4f999d920f0fd5bf65fb88382b6c0b52a3603cdbe5feda5` |

PDK `SOURCES`:

```
open_pdks e7a6777d157a9d94c7ac757457b9e4309e9e9000
```

## Correction: `schematic/xschem/mux4_2_portfix.sym`

The PDK's xschem symbol `libs.ref/gf180mcu_as_sc_mcu7t3v3/xschem/mux4_2.sym` netlists its pins in the order
`S0 S1 D C B A Y` (format string `@@S0 @@S1 @@D @@C @@B @@A @@Y`). The SPICE subcircuit of the same cell
(`libs.ref/gf180mcu_as_sc_mcu7t3v3/spice/gf180mcu_as_sc_mcu7t3v3.spice`) has the ports `C D Y B A S0 S1`, so every
netlist made with the PDK symbol mis-wires the mux. Both LVS tools failed on this macro until it was fixed.

**The fix:** `mux4_2_portfix.sym` is the PDK symbol with only the format's pin order changed, to `@@C @@D @@Y @@B @@A
@@S0 @@S1`. `std_mux4_2.sch` uses it. The layout, the GDS labels and the standard cell itself are unchanged.

**Checks with the fix** (13 Dec 2026): netgen "Circuits match uniquely", KLayout "Netlists match", Magic and KLayout DRC
0 violations.

**Other PDK symbols with the same fault** (signal-pin order of the format against the subcircuit; checked 13 Dec
2026): `mux4_1`, `and3_2/4`, `and4_2/4`, `or3_2/4`, `or4_2/4`, `nor3b_2`, `nor3bb_2`, `oa21_2/4`, `oa22_2/4`,
`oai21_2/4`, `oai22_2/4`. `inv`, `nand2`, `nor2`, `nand3`, `nor3`, `nand4`, `mux2`, `buff` and the tie cells are
consistent.
