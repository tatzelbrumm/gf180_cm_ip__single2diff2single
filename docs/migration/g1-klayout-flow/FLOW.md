# KLayout flow for gf180mcuD cells (session `g1-klayout-flow`)

Repository `tatzelbrumm/gf180_cm_ip__single2diff2single`, branch `claude/g1-klayout-flow`. Written 2026-12-01.
PDK `gf180mcuD` (open_pdks `e7a6777`), KLayout 0.30.12, klayout-pex 0.6.8, Magic 8.3.706, netgen 1.5.332.

## Decision

**KLayout layout-versus-schematic works for plain 6 V devices: yes**, verified on 2026-12-01 at 15:35 UTC.
Run the PDK's deck with `-rd combine=true` (section 2.3). It works only if:

1. **`combine=true`.** Without it, the deck compares finger by finger and fails on every multi-finger device.
   That is why the template's `klayout-lvs` (through `sak-lvs.sh -k`, which cannot pass `combine`) fails on the
   template's own inverter. The template's Makefile says so itself (`SKIP_KLAYOUT_LVS`).
2. **Labels on the label datatypes**: Metal1 34/10, Metal2 36/10, Metal3 42/10, Metal4 46/10, Metal5 81/10. The
   deck ignores text on the drawing layers 34/0 and 36/0, where the template's inverter has its labels. Its "match"
   is then made with unnamed nets.
3. **A netlist the deck can read.** Use `M` lines for MOS, with W = total width (all fingers), and
   `R a b sub <model> W= L=` for the poly resistors. The library writes it (`gf180prim.netlist`). For xschem
   netlists, see section 5.

With these, the comparison also checks the ports (`check_ports=true`, the deck's default). It catches both
deliberately wrong layouts (section 3).

Magic + netgen give the same verdicts on the same cells (section 4). Use them as a cross-check, and for any cell
that contains the pad library's silicide-blocked (`*_dss`) transistors or substrate diodes, where the KLayout
comparison is known to fail (`docs/PAD_STRUCTURES.md` section 14.2).

## 0. Container first

Common rules, first commands: `pip install --break-system-packages docopt-ng` and `export USER=root`.

**Check first whether the container's setup lost its apt step** (it did for this session):
`grep -c FAILED /foss/setup.log; command -v klayout; magic --version`. The symptoms of a lost apt step are:

- `/foss/setup.log` shows `503 Service Unavailable` from the Ubuntu mirror, then `SRC_APT_FAILED`,
  `MAGIC_FAILED`, `NETGEN_FAILED`;
- there is no `klayout` command;
- magic, netgen and xschem stop on `libtcl8.6.so`;
- magic 8.3.685 loads only the `minimum` tech (the PDK's tech file says `requires magic-8.3.693`).

Repair, about one minute as root, with the shared script on `migration` (`scripts/env/repair_setup.sh`, by the
coordinator; log `/foss/repair.log`):

```
bash scripts/env/repair_setup.sh
```

It reinstalls the setup script's apt list plus KLayout's `.deb`, builds Magic 8.3.706 and netgen 1.5.332 from source
and installs CACE. This session repaired its container by the same steps by hand (RUNLOG, 15:13 to 15:15).

If the Ubuntu mirror still refuses, `bash scripts/primitives/env/install_klayout_noapt.sh` gives at least KLayout:
the `.deb` unpacked, Qt and libgit2 from PyPI wheels, Ruby 3.2 from `/opt`. Magic and netgen stay broken until the
mirror answers. [V] The script ran from scratch in this session in 12 s.

**Tool versions this file was demonstrated with:** KLayout 0.30.12 (the `.deb` installed through apt), klayout-pex
0.6.8, Magic 8.3.706, netgen 1.5.332, ngspice 47 (`/foss/tools`), PDK `gf180mcuD` of open_pdks `e7a6777`.

## 1. The first cell

`macros/g1_pmos_pair_res/` uses the template's folder layout (layout, netlist, verification, render). It is a
pfet_06v0 pair with split sources and a ppolyf_u_1k resistor between the sources, which is the shape of the shared
unit cell:

- **Devices:** W 20 µm per device in 2 fingers of 10 µm, L 1 µm. RS = 150 kΩ in 4 segments of 1 x 37.5 µm.
- **Placement:** one A B B A row with dummies, in an n-well with an n+ tap ring. The resistor sits in the substrate
  below the row. A p+ ring goes around everything, and Dualgate covers all of it.
- **Wiring:** Metal1 and Metal2 only; Metal3 to Metal5 are empty [V].
- **Size:** 44.66 x 33.54 µm (`pr_bndry` 44.22 x 33.54 µm).
- **Picture:** `macros/g1_pmos_pair_res/render/g1_pmos_pair_res.png`.

Generate it and run every check of this file with one command (about 1 minute):

```
cd <repository root>; source .designinit   # sets PDK, PDKPATH (or: export PDK=gf180mcuD PDKPATH=/foss/pdks/gf180mcuD)
export USER=root
python3 scripts/primitives/cells/pmos_pair_res.py --out macros/g1_pmos_pair_res --check
python3 scripts/primitives/cells/sim_pmos_pair_res.py macros/g1_pmos_pair_res
```

It writes:

- `layout/g1_pmos_pair_res.gds`;
- `netlist/schematic/g1_pmos_pair_res_klayout.cdl` (KLayout) and `..._magic.spice` (netgen), the same circuit in two
  dialects;
- `verification/{drc,lvs,pex,magic,sim}/`.

`--check` calls `gf180prim.checks.run_all`. The commands below are what it runs, so each check can also be run by hand.

### Results on the first cell

All [V], 2026-12-01, outputs in `macros/g1_pmos_pair_res/verification/`:

| Check | Command (section) | Output file | Result |
| --- | --- | --- | --- |
| KLayout DRC, PDK deck, all rule decks except density and antenna | 2.1 | `drc/g1_pmos_pair_res.drc.log`, `.drc.lyrdb` | 743 rules executed, `DRC RESULT: SUCCESS (0 violations)`, 3.2 s |
| KLayout LVS, PDK deck, `combine=true`, `check_ports=true` | 2.2 | `lvs/g1_pmos_pair_res.lvs.log`, `.lvsdb`, `_extracted.cir` | `Congratulations! Netlists match.`, 4.2 s |
| Extraction, kpex 2.5D (KLayout engine), coupling caps | 2.4 | `pex/g1_pmos_pair_res_kpex25d_CC.spice` | 8 FETs, 4 resistor segments, 46 capacitors; ports B D1 D2 G1 G2 S1 S2 SUB |
| Simulation, reference vs extracted netlist | 2.5 | `sim/compare.md`, `sim/tb_*.log` | DC identical: 10 µA per drain, V(S1) = V(S2) = 3.958 V; Gm_d 8.737 µS at 1 kHz in both; 24.3 vs 34.1 µS at 1 GHz (extracted source capacitance) |
| Magic DRC | 4.1 | `magic/g1_pmos_pair_res.magic.drc/g1_pmos_pair_res.magic.drc.rpt` | `COUNT: 0` |
| Magic extraction + netgen | 4.2 | `magic/g1_pmos_pair_res.magic.lvs/g1_pmos_pair_res.lvs.out` | `Final result: Circuits match uniquely.`; 5 devices, 8 nets; `Cell pin lists are equivalent.` |

The extracted netlist of the LVS run (`lvs/g1_pmos_pair_res_extracted.cir`) shows that the deck combined the
devices as intended:

```
M$1 S1 B B B pfet_06v0 L=1U W=20U ...        <- end dummies DUM1 + DUM4 (off, on the well B)
M$2 D1 G1 S1 B pfet_06v0 L=1U W=20U ...      <- M1, two fingers combined
M$3 D2 B D1 B pfet_06v0 L=1U W=20U ...       <- inner dummies DUM2 + DUM3
M$4 S2 G2 D2 B pfet_06v0 L=1U W=20U ...      <- M2
R$12 S1 S2 SUB 150000 ppolyf_u_1k_6p0 L=150U W=1U   <- 4 segments in series, combined
```

## 2. KLayout commands for one cell

Variables: `G=<cell>.gds`, `C=<cell name>`, `N=<netlist>.cdl`, `K=$PDKPATH/libs.tech/klayout/tech`.

### 2.1 DRC

```
klayout -b -r $K/drc/gf180mcu.drc -rd input=$G -rd topcell=$C -rd report=$C.drc.lyrdb \
  -rd variant=gf180mcuD -rd run_mode=deep -rd threads=3 -rd decks=all,-density,-antenna > $C.drc.log 2>&1
```

- This is the template's `make klayout-drc` (`sak-drc.sh -k -l macro`), with the same switches. `decks=all` adds
  density (whole-die coverage rules such as `PL.8` and `M2.4`, which a single cell can never pass) and antenna.
- **How to read a pass:** the log's last `DRC RESULT: SUCCESS (0 violations)`, and about 743 `Executing rule` lines.
  Fewer rules means the deck did not run what you think. Count per rule from the report:
  `python3 -c "import klayout.rdb as r; d=r.ReportDatabase(''); d.load('$C.drc.lyrdb'); print({c.name(): c.num_items() for c in d.each_category() if c.num_items()})"`.

### 2.2 LVS

```
klayout -b -r $K/lvs/gf180mcu.lvs -rd input=$G -rd topcell=$C -rd schematic=$N \
  -rd report=$C.lvsdb -rd target_netlist=${C}_extracted.cir -rd run_mode=deep \
  -rd metal_top=11K -rd mim_option=B -rd metal_level=5LM -rd poly_res=1k -rd mim_cap=2 \
  -rd spice_net_names=true -rd spice_comments=false -rd check_ports=true -rd combine=true > $C.lvs.log 2>&1
```

- These are the switches of `sak-lvs.sh -k` for gf180mcuD, plus `combine=true`, with `check_ports=true` instead of
  `false`.
- `poly_res=1k` makes high-Rs poly extract as `ppolyf_u_1k`, or as `ppolyf_u_1k_6p0` under Dualgate. The layers are
  the same for 1k, 2k and 3k; this switch chooses the name.
- `check_ports=true` needs a labelled layout net for every schematic port. The substrate net is called `SUB`: label
  the p+ ring `SUB` and make `SUB` a port.
- **How to read a pass:** `INFO : Congratulations! Netlists match.` in the log. On a failure (`ERROR : Netlists don't
  match`), compare `${C}_extracted.cir` with the netlist first. Merged net names such as `S1|SUB` or `D1|D2` mean a
  short. An extra device with a strange gate net means a wiring error. The cross-reference is in `$C.lvsdb`; open it
  in the KLayout GUI's netlist browser, or read it as text.

### 2.3 Why `combine=true`, and what it does

`netlist.combine_devices` joins parallel MOS (same four nets; W is added) and series or parallel resistors, on
both the layout and the schematic side. Fingers of one device, and dummies that sit in parallel, become one
device each. With the default `combine=false`, the 10 + 10 fingers of the template's inverter stay 20 devices
against 2 in the netlist: `ERROR : Netlists don't match` [V]. With `combine=true`, the same layout and netlist
match [V]. Logs on branch `sudel_buecher`, `sudelbuecher/logs/migration/g1-klayout-flow/template_inverter/`:
`2026-12-01_inverter_make_klayout_lvs_default.log` (`make klayout-lvs`, `Selected COMBINE option: false`) and
`2026-12-01_inverter_klayout_lvs_combine_true.log`.

### 2.4 Extraction (KLayout engine)

```
kpex extract --pdk gf180mcuD --cell $C --gds $G --schematic $N --2.5D --mode CC \
  --out_dir pex/kpex --out_spice pex/${C}_kpex25d_CC.spice
```

- kpex runs the KLayout LVS deck first, then the 2.5D capacitance engine.
- The output is an ngspice subcircuit with the PDK device subcircuits (`X... pfet_06v0 l= w= as= ad= ps= pd=`,
  `X... ppolyf_u_1k_6p0 r_width= r_length=`) and `Cext_*` capacitors. Its ports are in alphabetical order:
  reorder them before you use it as a drop-in, as `sim_pmos_pair_res.py` does.
- `--mode RC` also extracts wire resistance; not tried here.
- [I] Accuracy is unverified: 2.5D is an analytical estimate.
- **Pass:** the file exists with a `.SUBCKT` whose ports carry the label names.
- **Note:** the template's `make klayout-pex` calls `kpex --magic`, which runs Magic's extractor inside kpex. Its
  `--2.5D` line is commented out. That target is therefore not a KLayout extraction.

### 2.5 Simulation of the extracted netlist

`scripts/primitives/cells/sim_pmos_pair_res.py <macro>` runs one testbench on the reference netlist and on the
extracted one.

- **Models:** `.include $PDKPATH/libs.tech/ngspice/design.ngspice`, `.lib .../sm141064.ngspice typical`,
  `.lib ... res_typical`.
- ngspice needs a `.spiceinit` with `set ngbehavior=hsa`. Without it the PDK models stop with
  `Undefined parameter [fnoicor]`.

## 3. The deliberately wrong layouts

```
python3 scripts/primitives/cells/pmos_pair_res.py --out macros/g1_pmos_pair_res --defect short \
  --name g1_pmos_pair_res_bad_short --check --only drc,lvs,magic_lvs
python3 scripts/primitives/cells/pmos_pair_res.py --out macros/g1_pmos_pair_res --defect gate \
  --name g1_pmos_pair_res_bad_gate --check --only drc,lvs,magic_lvs
```

| Layout | Defect | DRC | KLayout LVS | netgen |
| --- | --- | --- | --- | --- |
| `g1_pmos_pair_res_bad_short` | Metal2 bridge between the D1 and D2 straps | clean | `Netlists don't match`; extracted net `D1\|D2` | `Netlists do not match`, 7 nets against 8 |
| `g1_pmos_pair_res_bad_gate` | one finger of M1 wired to the G2 strap | clean | `Netlists don't match`; extra `M$7 S1 G2 D1 B ... W=10U` | `Netlists do not match`, 6 devices against 5 |

All [V], logs in `macros/g1_pmos_pair_res/verification/{lvs,magic}/g1_pmos_pair_res_bad_*`. One real error was also
caught on the way. In the first version of the generator, a Metal1 tab of the S1 connection touched the p+ ring.
KLayout LVS reported the extracted net `S1|SUB`, and the fix is in `pmos_pair_res.py` (the ring now clears all metal).

## 4. Secondary path: Magic and netgen

The template's recipes, as `gf180prim.checks.magic_drc` and `magic_lvs` call them:

### 4.1 Magic DRC

```
sak-drc.sh -m -f "*" -w <workdir> $G
```

**Pass:** `[INFO] COUNT: 0` in `<workdir>/$C.magic.drc/$C.magic.drc.rpt`.

### 4.2 Magic extraction + netgen

```
sak-lvs.sh -w <workdir> -s <cell>_magic.spice -l $G -c $C
```

- The netlist is netgen-style: `XM.. d g s b pfet_06v0 L= W=<total> nf= m=1` and
  `XR.. a b sub ppolyf_u_1k_6p0 r_width= r_length= m=1`.
- netgen's setup combines fingers and series segments itself; no switch is needed.
- Magic reads the labels on 34/10 and 36/10 as ports (the extracted `.subckt` has them).
- **Pass:** `[INFO] Magic+Netgen LVS is OK` on stdout, and in `<workdir>/$C.magic.lvs/$C.lvs.out`
  `Final result: Circuits match uniquely.` and `Cell pin lists are equivalent.`

Magic needs 8.3.706 here: 8.3.685 does not load this PDK's tech file (section 0).

## 5. The template's own recipes, as they run in this container

Reproduced on `macros/inverter` of `Belal-Elshinnawey/gf180mcu_chipalooza_analog_project` (commit `7b6e5c6`),
2026-12-01, in a scratch clone. [V] for every line:

| Target | Result | Change needed |
| --- | --- | --- |
| `make klayout-drc` | clean, 743 rules, 6 s | none, once `klayout` exists (section 0) |
| `make klayout-lvs` | first fails in xschem: `invalid command name "ï»¿#"` | the template's `xschemrc` files (4 of them) start with a UTF-8 byte order mark: strip it (`sed -i '1s/^\xEF\xBB\xBF//' <file>`) |
| `make klayout-lvs`, after that | `Netlists don't match` | the deck needs `combine=true` (section 2.3); `sak-lvs.sh` cannot pass it, so call the deck directly |
| `make magic-drc` | `COUNT: 0` | none |
| `make magic-lvs` | `Magic+Netgen LVS is OK` | the same BOM fix |
| `make klayout-pex` | writes a netlist | it is Magic's extraction (`kpex --magic`); use `kpex --2.5D` for KLayout's (section 2.4) |
| `make magic-pex` | writes a netlist | none |

For netlists made with xschem (`make klayout-lvs-netlist`: `lvs_netlist 1`, `spiceprefix 1`), the template's
inverter writes `M` lines with total W and `nf`, which the deck reads as they are. For resistors and capacitors that
xschem writes as subcircuits, the deck has `-rd schematic_translate=true`. It runs the PDK's converter
`gf180_xschem_klayout_spice_convert.py`, which calls itself "a stopgap measure". [U] That switch was not tried on
this cell.

## 6. Pitfalls found on the way

- **The PDK's PCells**, library `gf180mcu_klayoutapi`, load in plain `python3` (`gf180prim.pdk_pcells`).
  - `pfet`/`nfet` with `bulk="Guard Ring"` and `volt="6V"` are DRC clean alone. With `bulk="None"` they violate
    `DF.13_MV`, because no tap lies within 15 µm.
  - The high-Rs resistor's `w` is the body length and its `l` the width.
  - A PCell placed with nothing connected has no pins, and the LVS deck drops its devices from the extracted
    netlist. [V] An empty `.SUBCKT` for a lone `pfet` PCell.
- **The library draws MOS rows and resistor segments directly** (`gf180prim.mos`, `gf180prim.res`). This allows
  shared columns, dummies and A B B A orders. The geometry copies the DRC-clean PCells, and each value names its
  rule (`gf180prim/tech.py`).
- **HRES.1:** the RESISTOR layer (62/0) of neighbouring segments must be one shape if they are closer than 0.4 µm.
  `res.string()` draws one box around the string.
- **CO.7:** a contact in an end column of a row must sit against the outer COMP edge, not in the middle, to keep
  0.15 µm to the gate.

## 7. Rerun everything

```
bash scripts/env/repair_setup.sh                          # only if section 0 applies (from migration)
pip install --break-system-packages docopt-ng; export USER=root
export PDK=gf180mcuD PDKPATH=/foss/pdks/gf180mcuD PDK_ROOT=/foss/pdks
M=macros/g1_pmos_pair_res
python3 scripts/primitives/cells/pmos_pair_res.py --out $M --check
python3 scripts/primitives/cells/pmos_pair_res.py --out $M --defect short --name g1_pmos_pair_res_bad_short --check --only drc,lvs,magic_lvs
python3 scripts/primitives/cells/pmos_pair_res.py --out $M --defect gate  --name g1_pmos_pair_res_bad_gate  --check --only drc,lvs,magic_lvs
python3 scripts/primitives/cells/sim_pmos_pair_res.py $M
```

**Expected:**

- first command: `drc PASS`, `lvs PASS match`, `pex PASS`, `magic_drc PASS COUNT 0`, `magic_lvs PASS`;
- both defect runs: `drc PASS`, `lvs FAIL mismatch`, `magic_lvs FAIL`;
- simulation: the table of section 1.
