# scripts/primitives: layout generators for gf180mcuD primitives

Owner: session `g1-klayout-flow` (branch `claude/g1-klayout-flow`). The primitive sessions extend it. If you change
a shared module (`gf180prim/*.py`), say so at the top of your summary, because other sessions use it too.
Commands and check results: `docs/migration/g1-klayout-flow/FLOW.md`.

Plain Python on the KLayout module (`import klayout.db`), no KLayout window. Run it from the repository root, with
`scripts/primitives` on the path:

```
export USER=root PDK=gf180mcuD PDKPATH=/foss/pdks/gf180mcuD
python3 scripts/primitives/cells/pmos_pair_res.py --out macros/g1_pmos_pair_res --check   # the example cell
cd scripts/primitives && python3 -m gf180prim.checks <gds> <cell> --cdl <cdl> --spice <spice>  # checks only
```

## Modules (`gf180prim/`)

| Module | What it gives you |
| --- | --- |
| `tech` | GDS layers (`L`), the rule values used, each with its rule name from the PDK deck (`R`), grid snapping. The DRC run decides, not this table. |
| `geom` | `Box` (µm, `grow`, `union`, `around`) and `Builder`: one GDS cell. Its methods are `box(layer, Box)`, `label(layer, x, y, text)`, `insert(other_builder, dx, dy, rot, mirror)`, `merge_layer`, `bbox`, `write`. |
| `route` | `cut_array` / `contacts` / `vias` (centred and on grid; the larger spacing of large arrays is applied); `strap(metal, x1, y1, x2, y2, w)`; `via_stack(box, lower="m1", upper="m2")`; `pin(metal, box, name)`. **Defaults are Metal1/Metal2**; upper metals only when passed explicitly. |
| `mos` | `Finger(device, gate, left, right)`. `mos_row(b, "p"/"n", fingers, w, l)` draws one diffusion strip with all fingers, shared source/drain columns, gate contact heads (top or bottom per finger) and Metal1 stubs. `route_columns()` connects columns to Metal2 straps per net; `route_gates()` does the same for gates. `abba_pair()` gives the finger list of an A B B A pair with split sources and dummies. |
| `res` | `segment()`: one `ppolyf_u_1k` segment (geometry of the DRC-clean PDK PCell; `hv=True` puts it under Dualgate, so it extracts as `ppolyf_u_1k_6p0`). `string()`: n segments in series, serpentine on Metal1. `resistance()`. |
| `guard` | `ring(b, inner, kind="ptap"/"ntap", width, space, sides="nsew")`: a p+ substrate ring, or an n+ tap ring with its n-well, densely contacted, on Metal1. Leave sides out (`sides="nse"`) to share them with a neighbour. |
| `netlist` | `Netlist(name, ports)`, with `.mos()` and `.res()`, writes both LVS dialects: `.cdl()` for KLayout (M with total W, `R a b sub model W= L=`) and `.spice()` for netgen (`XM ... W= nf=`, `XR ... r_width= r_length=`). |
| `pdk_pcells` | the PDK's own 31 device PCells (`gf180mcu_klayoutapi`): `names()`, `params(name)`, `place(b, name, params, x, y)`. Read the notes in the module before you trust a PCell for LVS. |
| `checks` | `drc()`, `lvs()`, `pex()`, `magic_drc()`, `magic_lvs()`, `run_all()`: each runs the commands of FLOW.md and returns pass/fail with the report paths, read from the reports, not from exit codes. |
| `render` | `python3 -m gf180prim.render <gds> <png>`: a picture with the PDK's layer colours. |

## Conventions that make LVS work (FLOW.md, Decision)

- Put pin labels on the **label datatype** of their metal (`route.pin()` does): 34/10 for Metal1, 36/10 for Metal2.
- Label the p+ substrate ring **`SUB`** and make `SUB` a port; the KLayout deck calls the substrate net SUB.
- Dummies are real devices for LVS: list them in the reference netlist (`mos_row` fingers whose device name starts
  with `DUM`). Put gate and both columns on the bulk net, so that they are off.
- Every cell gets a reference netlist written by its generator, from the same parameters as the layout.

## Rules the generators already respect (found by DRC, see FLOW.md section 6)

- **6 V devices:**
  - Dualgate over all of them, enclosing COMP by 0.24 µm and poly by 0.40 µm;
  - no `V5_XTOR` (with it a device extracts as `*_05v0`);
  - L ≥ 0.55 µm for PMOS and ≥ 0.70 µm for NMOS.
- **Taps:** every device COMP within 15 µm of a tap (`DF.13_MV` / `DF.14_MV`); the rings provide this.
- **End columns:** contacts at the outer COMP edge (`CO.7`).
- **Resistors:** one RESISTOR (62/0) shape over a whole resistor string (`HRES.1`).

## Files

- `cells/pmos_pair_res.py`: the first cell, a pfet_06v0 pair, a ppolyf_u_1k resistor and guard rings, in the shape
  of the shared unit cell. It also shows how to put a cell together.
- `cells/sim_pmos_pair_res.py`: reference netlist against extracted netlist, in ngspice.
- `env/install_klayout_noapt.sh`: KLayout without apt, for a container whose setup lost its apt step while the
  Ubuntu mirror still refuses. The normal repair is `scripts/env/repair_setup.sh` (FLOW.md section 0).
