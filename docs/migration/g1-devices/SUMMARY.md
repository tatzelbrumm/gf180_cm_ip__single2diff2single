# g1-devices: what the 6 V devices can do between 3.0 and 5.5 V

Session `g1-devices`, branch `claude/g1-devices` of `tatzelbrumm/gf180_cm_ip__single2diff2single`, 2026-12-01.
Testbenches and drivers: `testbenches/devices/`. Tables (CSV): `docs/migration/g1-devices/data/`.
Models: `/foss/pdks/gf180mcuD/libs.tech/ngspice/sm141064.ngspice` (`design.ngspice` included first), ngspice-47.
Foundry numbers: `google/gf180mcu-pdk`, `docs/physical_verification/design_manual/` (cloned read only; commit not recorded,
checked 2026-12-01) and `docs/analog/spice/elec_specs/tables_clear/` of the same repository.

Status tags: **[V]** verified by a simulation or by reading the cited file in this session, **[I]** inferred, **[U]** unverified.

## 0. Assumptions and departures (read first)

1. **W is the total width in this ngspice/BSIM4 build, `nf` only splits it** **[V]** (`nfet_06v0 w=10u nf=2` carries the same
   current as `w=10u nf=1`, `w=20u nf=1` carries twice; probe `/var/tmp/t3.cir`, log in the notes folder). The model bins end at
   W = 100 um per instance, so the 296 um output NMOS is simulated as 8 instances of one finger each.
2. Per-finger instances of the `_dss` subcircuit are used on purpose: the subcircuit does **not** pass `m` to its series resistors
   (`sm141064.ngspice` line 37039 ff., `xr1`/`xr2` carry `wr=w` only), so `m=4` would give four times the drain-side resistance.
   Never use `m` on a `_dss` instance; instantiate it several times. **[V]** by reading.
3. Constant-current thresholds use `Id = 0.1 uA * W/L`. The "model Vth" columns are the BSIM4 `vth` of the operating point.
4. Item 4 and 5 use the resistor / capacitor corner libraries of the PDK (`res_typical|ss|ff`, `moscap_typical|ss|ff`), which are
   separate from the MOS corners (`typical|ff|ss|sf|fs`). The mapping to use for "joint corners" is the schematic sessions' call;
   it is not made here. Note the direction: `res_ss` is **high** R (+20 %), `moscap_ss` is **high** C (+10 %), `moscap_ff` low C.
5. Nothing in this task is a circuit; the folded-cascode paragraph is arithmetic on the tables, not a design.

## 1. The three first criteria, as far as device data goes

| Criterion | Result |
| --- | --- |
| (1) Headroom at 3.0 V | Worst case over five corners and -40/27/125 C, L = 1 um, 1 uA per um of W: NMOS Vgs 0.61 to 1.03 V, Vdsat 0.08 to 0.15 V; PMOS |Vgs| 0.91 to 1.34 V, Vdsat 0.19 to 0.31 V (`data/{n,p}fet_06v0_density_table.csv`). Section 2 turns this into stack heights. |
| (2) Voltage each device sees at 5.5 V | The foundry manual's limit for the 6 V gate oxide is **6.0 V DC** between the gate and any other node (6.5 V for the 5 V option) and a **10 % overshoot tolerance on the supply** (manual 14.1.2, 14.1.4.2). BVDSS (punch-through) is >= 8.5 V at W/L 10/0.7 (N) and 10/0.55 (P). 5.5 V on gate-source, gate-drain or drain-source is therefore inside the manual's limits with 0.5 V margin on the oxide. The owner's rule (no minimum length where a device can see the full supply) is stricter than the manual; it is not contradicted. The models contain only junction breakdown at 11 V (MOS `bvs=11`, diode models `bv=11` / `10.5`) **[V]** (`sm141064.ngspice`, model `nfet_06v0.0`, lines 38375-38406); there is no oxide breakdown, no punch-through, no hot-carrier or aging model, so a simulation never flags an over-voltage in the design range; every device needs a voltage check on its own. Details in section 3. |
| (3) Pad pin outside the rails, ring unpowered | Not a device-level question and not simulated here. Device facts that matter for it: junction breakdown min 8.5 V (N+/P-, 6 V NMOS), -8.5 V (P+/N-, 6 V PMOS), Nwell/P-substrate min 10 V (section 3); the `np_junction` diodes inside the `_dss` subcircuits have no breakdown parameter **[V]** (`sm141064.ngspice` lines 37731-37751), and the models' junction breakdown sits at 11 V, so overstress between 8.5 V (spec minimum) and 11 V is not seen by the model. |

## 2. Item 1: `nfet_06v0`, `pfet_06v0` (10 um wide, one finger), L = 0.7, 1, 2, 4 um

Files: `data/nfet_06v0_vgs_sweep.csv`, `data/pfet_06v0_vgs_sweep.csv` (4020 rows each: Vgs sweep at |Vds| = 1.5 V, Vsb = 0, with
current density, gm/Id, model Vth, overdrive, Vdsat, gm/gds at Vds 1.5 and 0.5 V, gds, fT), and
`data/{n,p}fet_06v0_density_table.csv` (interpolated at 0.1, 0.3, 1, 3, 10 uA/um: Vgs, Vth, overdrive, Vdsat, gm/Id, gm/gds,
gds, "half-gain" Vds). Driver `testbenches/devices/run_mos.py`, testbench `tb_mos_dc.cir.in`. 120 runs, all converged.

**Thresholds** (constant current `0.1 uA * W/L`, linear region), typical 27 C, and the spread over corners and temperature:

| L (um) | NMOS typ | NMOS min..max | PMOS typ | PMOS min..max |
| --- | --- | --- | --- | --- |
| 0.7 | 0.717 | 0.474 .. 0.919 | 0.943 | 0.696 .. 1.156 |
| 1 | 0.723 | 0.479 .. 0.923 | 0.959 | 0.721 .. 1.167 |
| 2 | 0.703 | 0.457 .. 0.905 | 0.978 | 0.746 .. 1.178 |
| 4 | 0.691 | 0.443 .. 0.893 | 0.986 | 0.759 .. 1.184 |

Minimum is fast corner at 125 C, maximum slow at -40 C. The models reproduce the foundry spec table (Vt0, Idsat at |Vgs| = |Vds| = 6 V)
at W/L 10/0.7 and 10/0.55 in all five corners, with the slow and fast corners landing on the spec limits: `data/model_vs_manual.csv`
**[V]** (e.g. NMOS Idsat 564 uA/um typical against 570 spec; Vt0 0.601 ff, 0.851 ss against 0.61 .. 0.85).

**Worst case over all corners and temperatures, L = 1 um** (columns: min .. max; "typ" = typical, 27 C):

| Id/W (uA/um) | NMOS Vgs | NMOS Vdsat | NMOS gm/Id typ | NMOS gm/gds at Vds 1.5 V | PMOS \|Vgs\| | PMOS Vdsat | PMOS gm/Id typ | PMOS gm/gds at Vds 1.5 V |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 0.3 | 0.52 .. 0.95 | 0.05 .. 0.09 | 17.9 | 148 .. 188 | 0.76 .. 1.21 | 0.11 .. 0.18 | 11.3 | 351 .. 450 |
| 1 | 0.61 .. 1.03 | 0.08 .. 0.15 | 12.9 | 145 .. 182 | 0.91 .. 1.34 | 0.19 .. 0.31 | 6.6 | 198 .. 274 |
| 3 | 0.74 .. 1.13 | 0.13 .. 0.24 | 7.9 | 115 .. 151 | 1.16 .. 1.55 | 0.31 .. 0.53 | 3.7 | 99 .. 151 |
| 10 | 0.98 .. 1.33 | 0.24 .. 0.42 | 3.9 | 67 .. 102 | 1.60 .. 2.13 | 0.57 .. 0.97 | 1.8 | 38 .. 69 |

(`data/*_density_table.csv`; the same table for L = 0.7, 2, 4 is in the CSV.) Other points worth knowing:

* L = 0.7 um is a poor gain device: NMOS gm/gds is only 47 .. 71 at 1 uA/um and does not improve with lower current density
  (compare 145 .. 182 at L = 1 um). Do not use L = 0.7 um where gain or a mirror ratio matters; L = 1 um is the shortest sensible length.
* The PMOS needs about 0.2 V more overdrive than the NMOS for the same current density (lower mobility) and has a larger Vth.
* The Vds at which gm/gds has fallen to half its value at 1.5 V ("half-gain Vds", CSV column `vds_half_gain_V`) is 0.55 to 0.6 V for
  the NMOS and about 0.7 V for the PMOS at 1 uA/um, L = 1 um, i.e. 2 to 4 times Vdsat. Keep a device at least that far above Vdsat if its output
  resistance matters. At Vds = 0.5 V gm/gds is already down to 70 .. 80 (N) and 70 .. 87 (P) at L = 1 um.
* gm/Id at 0.3 uA/um (weak to moderate inversion, L = 0.7 .. 1 um) is 14 to 24 1/V (NMOS) and 11 to 17 1/V (PMOS) over corners and temperature. At 3 uA/um and above the PMOS delivers
  less than 4 gm per Id (3.7 typical at L = 1 um).

**What fits under 3.0 V (arithmetic on the table above, worst case slow / cold for Vgs, slow / hot for Vdsat):**

* One diode-connected NMOS at 1 uA/um needs up to 1.03 V, one PMOS up to 1.34 V. A stack of two PMOS diodes needs 2.7 V and leaves
  0.3 V for its current source: possible only at <= 0.3 uA/um. Three stacked NMOS diodes (3.1 V) do not fit at 1 uA/um at all.
* A saturated device needs Vds >= Vdsat plus a margin. At 1 uA/um and L = 1 um budget 0.15 V + margin (N), 0.31 V + margin (P);
  at 3 uA/um 0.24 V (N) and 0.53 V (P).
* **Folded cascode with PMOS input pair:** pair at 1 uA/um with its tail source at 1 uA/um: |Vgs| 1.34 V + Vdsat(tail) 0.31 V = 1.65 V,
  so the top of the input common-mode range is 3.0 - 1.65 = **1.35 V** in the worst corner (about 1.6 V typical: 1.14 V + 0.24 V). The bottom is not
  limited: the PMOS pair stays saturated while its drain is below Vcm + |Vthp|, so the input can reach 0 V. The PMOS pair is the
  right choice for an input that goes down to ground. Raising pair and tail to 3 uA/um costs 0.4 V of input range (Vgs 1.55 V + Vdsat 0.53 V: top at 0.92 V).
* **Cascoded mirror load (NMOS):** a self-biased cascode (Vgs on top of Vdsat) costs up to 1.03 + 0.15 = 1.18 V at the bottom; with a
  PMOS cascode source above it (1.34 + 0.31 = 1.65 V) only 0.17 V of output swing remains at 3.0 V. **Wide-swing biasing is required**
  (at 1 uA/um: bottom 2 Vdsat = 0.16 .. 0.29 V, top 2 Vdsat of the PMOS branch = 0.37 .. 0.63 V); the output swing is then 2.1 V (worst case) to 2.5 V; at 3 uA/um 1.5 V in the worst case (0.47 V + 1.06 V used). The
  bias generator needs one Vgs + Vdsat of its own, which fits.
* **Class-AB output stage:** the control stage of a translinear class-AB drive stacks one NMOS and one PMOS Vgs between the two output gates:
  at 0.3 uA/um (quiescent density of the replica legs, order of magnitude) 0.52 .. 0.95 + 0.76 .. 1.21 = up to 2.2 V,
  at 1 uA/um up to 2.4 V, at 3 uA/um up to 2.7 V; the current source feeding the stack has the rest. Keep the replica density at or below about 1 uA/um for a 3.0 V supply.
  The pad's own output transistors at full drive (section 4) are not the limit: at 3.0 V gate drive 9 to 22 Ohm (296 um NMOS) and 13 to 33 Ohm (720 um PMOS) over all corners and temperatures.

## 3. Item 2: voltage limits of the 6 V devices

From the foundry manual and its spec tables (all **[V]**, read in the cloned `google/gf180mcu-pdk`):

| Limit | Value | Source (relative to `docs/`) |
| --- | --- | --- |
| Supply of HV devices | "5 V/6 V depending on the process option", **10 % overshoot tolerance**; drain and gate voltages shall not exceed the maximum operating voltage by more than 10 % | `physical_verification/design_manual/drm_14_1.rst` (14.1.2) |
| Gate oxide, DC, any gate-to-node voltage | 3.63 V (thin), **6.5 V (5 V option) / 6 V (6 V option)**; periodic excursions above it allowed by duty cycle (TDDB) | `drm_14_1.rst` (14.1.4.2) |
| Oxide breakdown BVox | 6 V gate: NMOS -12 V max (typ -16), PMOS 12 V min (typ 16) | `analog/spice/elec_specs/tables_clear/5_General_Specification4.csv` |
| Junction breakdown | N+/P- 6 V NMOS: >= 8.5 V (typ 11); P+/N- 6 V PMOS: <= -8.5 V (typ -10.5); Nwell/P-substrate >= 10 V (typ 14) | `5_General_Specification5.csv` |
| BVDSS (punch-through) | NMOS W/L 10/0.7: >= 8.5 V (typ 11); PMOS 10/0.55: <= -8.5 V (typ -10.5) | `2_Medium_Voltage_Devices6v.csv` |
| Off current | measured at \|Vds\| = **6.6 V**, 25 C: typ 1, max 10 pA/um, device W/L 10/0.7 and 10/0.55 | same |
| Hot carriers | HCI degrades short-channel devices, strongest in the linear region and in reverse (source-drain swapped) operation; use longer than minimum L where it matters (a, b, e of 14.1.4.1); circuits with slow edges into high loads (pad drivers) are named as a concern | `drm_14_1.rst` (14.1.4.1) |
| Burn-in | 150 C junction, 1.1 x VDD | `drm_14_1.rst` (14.1.3) |
| Temperature | -40 to 125 C design range | `drm_14_1.rst` (14.1.1) |
| Model bins | `nfet_06v0`: L 0.7 .. 50 um (a second bin for L = 0.6 um); `pfet_06v0`: L >= 0.5 um; W 0.3 .. 100 um per instance | `sm141064.ngspice` (`lmin`, `wmin` lines in each bin) |

Reading for the design range 3.0 to 5.5 V: the manual's maximum operating voltage for this device is 6 V (6.6 V with the overshoot
rule, which is the voltage at which the foundry measures Ioff); 5.5 V is inside it. The 6 V device is the one the model describes: the
model reproduces the 6 V spec (Idsat at |Vds| = |Vgs| = 6 V) **[V]** (`data/model_vs_manual.csv`). The manual does not give a drain-to-source
limit shorter than BVDSS; the 6 V ceiling on Vds and Vgs is the operating limit, and the owner's no-minimum-length rule adds a margin on top.

## 4. Item 3: `_dss` devices against plain devices at the pad's output transistor sizes

Blocks (one subcircuit instance per finger): output pad NMOS 8 x 37 um, L 0.8; input pad NMOS 8 x 38 um, L 1.15; output pad PMOS 12 x 60 um, L 0.7;
input pad PMOS 12 x 40 um, L 0.7. Flavours: `dss` (PDK subcircuit with its default blocks, drain 3.78 um NMOS / 2.78 um PMOS, source 0.28 um,
the values in `scripts/pcells/README.md`), `plain` (bare `nfet_06v0` / `pfet_06v0`), `plainR` (plain plus series resistors on drain and source side from
`rsh * block length / W` at nominal, plus the junction area and perimeter AD, PD, AS, PS of the blocked diffusion). Files:
`data/dss_id_vds.csv` (typical, 27 C, Vgs 1.5 .. 5.5 V, Vds 0 .. 6.6 V), `data/dss_ron.csv` (50 mV, all corners and temperatures),
`data/dss_sat_check.csv`, `data/dss_cdrain.csv`. Driver `run_dss.py`, testbenches `tb_dss_dc.cir.in`, `tb_dss_cap.cir.in`; 180 DC runs (one 2-D sweep each).

* **Saturation behaviour: fine.** Id rises monotonically with Vds in all 900 cases (900 cases: 4 blocks x 3 flavours x 15 corner/temperature combinations x 5 gate voltages,
  `dss_sat_check.csv`, column `id_monotonic_in_vds`, all `yes`), gds is positive everywhere (smallest 0.04 mS for the
  input PMOS block at Vgs 1.5 V). From Vds = 2.5 to 5.5 V the typical-corner current rises by 4 to 6 % (NMOS, Vgs 3.3 .. 5.5 V) and 7 to 15 % (PMOS); to 6.6 V by 7 to 17 %.
  No kink, no snapback, no negative resistance: **no snapback is modelled** (BSIM4, no ESD or avalanche model, **[V]** section 7.1 of `docs/PAD_STRUCTURES.md` and
  the model header). At Vgs 5.0 .. 5.5 V the PMOS block has gm/gds of only 1.4 .. 2.2 at Vds 2.5 V (still in the triode/saturation transition).
* **On-resistance** (`dss_ron.csv`, at |Vds| = 50 mV, whole block): output NMOS (296 um) 6.4 .. 15.0 Ohm at |Vgs| = 5.0 V and 8.3 .. 20.1 Ohm at 3.3 V over all
  corners and -40 .. 125 C (typical 27 C: 9.3 Ohm at 5.0 V, 12.3 Ohm at 3.3 V); output PMOS (720 um) 9.1 .. 20.5 Ohm at 5.0 V and 12.2 .. 29.9 Ohm at 3.3 V.
  Input pad blocks (304 um NMOS, 480 um PMOS): 8.4 .. 20.2 Ohm (N) and 13.6 .. 30.7 Ohm (P) at 5.0 V. At 3.0 V gate drive the worst cases are 21.9 Ohm (out N) and 33.1 Ohm (out P).
* **dss against plain:** the bare device's on-resistance is 3 to 12 % lower than the `_dss` one (ratio plain/dss 0.88 .. 0.97 over 240 corner/T/Vgs points); the
  drain-side block adds 227 Ohm um / W for the NMOS (60 Ohm/sq x 3.78 um) and **514 Ohm um / W for the PMOS (185 Ohm/sq x 2.78 um)**. The "about 230 Ohm um" in the task
  holds for the NMOS only. Source side 17 Ohm um (N), 52 Ohm um (P).
  The bare device also has **no junction capacitance on the drain** unless AD/PD are given: node capacitance at the drain (device off, 10 MHz, `dss_cdrain.csv`)
  is 1.38 pF (out N, `dss`) / 2.49 pF (out P) at Vds = 0 and 0.75 / 1.39 pF at 5 V, against 0.16 / 0.38 pF for the bare device. Plain plus series R plus AD/PD/AS/PS gives
  1.31 / 2.32 pF, within 7 % of `dss`.
* **plainR against dss:** Ron ratio 0.976 .. 1.042 (mean 1.001, 240 points); typical 27 C identical to within 1 per mille. The difference over corners and
  temperature comes from the diffusion resistor model inside the `_dss` subcircuit (`nplus_u_m2` / `pplus_u_m2`, with `r_tc1 = 1.36e-3 / 1.375e-3` per K and its own corner dependence),
  which a fixed series resistor does not have.

**Recommendation to the output pad session: simulate with the `_dss` models**, instantiated once per finger or per leg (never with `m` > 1, assumption 2). They are the same
transistors as in the layout (so also the LVS / PEX targets), carry the temperature and corner dependence of the blocked diffusion and its junction capacitance. Plain devices plus a series
resistor give the right DC resistance only at 27 C typical and the wrong drain capacitance by a factor of 8 unless AD/PD/AS/PS are set by hand. If plain devices are used anyway
(for example for the replica legs, which are the same fingers), use the `plainR` recipe of `run_dss.py` function `devices()`: 60 * 3.78 / W_um Ohm (N) or 185 * 2.78 / W_um Ohm (P) on the drain, 60 * 0.28 / W_um (N) or
185 * 0.28 / W_um (P) on the source, and `ad = W*3.78e-12`, `pd = 2*(W+3.78)e-6`, `as = W*0.28e-12`, `ps = 2*(W+0.28)e-6` (W in um, N; 2.78 for P).
Keep the drain on the pad side: the blocks are asymmetric, and a reverse-mode (pad below ground / above the ring) simulation must not swap the terminals in the netlist.

## 5. Item 4: MOS capacitors

Files: `data/moscap_cv.csv` (C per um2 against Vgb, -5.5 .. 5.5 V in 0.05 V steps, four devices x three corners x three temperatures), `data/moscap_pair_variation.csv`
(variation against DC offset and swing, singles and pairs), `data/moscap_pair_windows.csv`. Driver `run_moscap.py`, testbench `tb_moscap_cv.cir.in` (AC 1 MHz at every DC point, W = L = 10 um).

**Model** (lines 39037-39076 of `sm141064.ngspice`): one behavioural capacitor `C = corner * W * L * (c1 + c2 * tanh(c3 * V(1,2) + c4))`, node 1 gate, node 2 bulk
(pin order of the xschem symbols, `xschem/gf180mcu_fd_pr/*.sym`). Simulation shows AC capacitance and transient current `i = C(V) dV/dt` follow this expression exactly
**[V]**. It is lossless (no series resistance, no leakage), has **no temperature dependence** (0.0 change from -40 to 125 C), **no mismatch**, corners are plain factors
0.9 (`moscap_ff`) and 1.1 (`moscap_ss`).

| Device | C low .. high (fF/um2) | Transition at Vgb | Mode |
| --- | --- | --- | --- |
| `cap_nmos_06v0` | 0.037 .. 2.177 | +0.67 V (high above) | inversion, NMOS in p-well |
| `cap_pmos_06v0` | 0.037 .. 2.177 | -0.92 V (high below) | inversion, PMOS in n-well |
| `cap_nmos_06v0_b` | 0.43 .. 2.156 | -0.70 V (high above) | accumulation, NMOS in n-well |
| `cap_pmos_06v0_b` | 0.46 .. 2.190 | +0.45 V (high below) | accumulation, PMOS in p-well |

Foundry spec for 6 V gate oxide: 1.8 .. 2.8 fF/um2, typ 2.3 (`5_General_Specification3.csv`); the model is 5 % below typical at the high plateau.

**Bulk terminal without deep n-well [I]:** in the KLayout LVS deck (`klayout/tech/lvs/rule_decks/moscap_extraction.lvs`) the second terminal is `lvpwell_con` for
`cap_nmos_06v0`, `ptap` for `cap_pmos_06v0_b`, `nwell_con` for `cap_pmos_06v0` and `cap_nmos_06v0_b`. Without a deep n-well a p-well is the substrate, so **`cap_nmos_06v0` and
`cap_pmos_06v0_b` can only be gate-to-VSS capacitors**; only `cap_pmos_06v0` and `cap_nmos_06v0_b` (n-well) have two free terminals.

**Variation over a swing of +-2 V** (terminal voltage U = V(A) - V(B) in [U0 - 2, U0 + 2], variation = (max - min) / (max + min) in per cent):

* **Two caps back to back (antiparallel, C(U) + C(-U)) about 0 V, the Miller-pair arrangement: nothing reaches 3 %.** `cap_nmos_06v0` / `cap_pmos_06v0` pair: +-93 %
  (the dip at |U| < 0.7 V); `cap_nmos_06v0_b` pair: +-15.5 %; `cap_pmos_06v0_b` pair: +-15.3 %; mixed n+p pairs +-16.5 % (b types, same orientation) to +-97 %.
  With a swing of +-1 V: +-7.8 % / +-10.8 % for the two _b pairs, +-93 % for the plain pairs. The IHP figure of +-3 % was reached there with a one-sided bias
  (each capacitor between 0.15 and 1.25 V, in accumulation), not about zero. **Not reproduced here** with a symmetric pair.
* **What does reach +-3 %:** keep the capacitor in one state over the whole swing by DC bias (`data/moscap_pair_windows.csv`, single devices, +-2 V swing):
  `cap_nmos_06v0_b` for Vgb >= 0.75 V everywhere (swing centred at >= +2.75 V): +-1.8 % at the edge, +-0.4 % at +3.5 V; `cap_pmos_06v0_b` for Vgb <= -0.5 V: +-2.5 % at the edge, +-0.15 % at -3.5 V;
  `cap_nmos_06v0` for Vgb >= 1.0 V: +-0.8 % (C 2.18 fF/um2); `cap_pmos_06v0` for Vgb <= -1.25 V: +-0.8 %.
  An antiparallel pair works the same way, with the swing centred at |U0| >= 3 V for +-2 V: the plain pairs are flat to <= 0.8 % once |U| stays above 1.0 V, the `cap_pmos_06v0_b` pair to <= 2.7 % once |U| stays above 1.25 V
  (2.2 fF/um2 plain, 2.7 fF/um2 _b: one capacitor in its high state plus the tail of the other); the `cap_nmos_06v0_b` pair stays above 4.7 % because the other device sits on its sloping tail.
* Hence for a Miller capacitor under 3.0 V: with a +-2 V swing the gate-bulk voltage of `cap_nmos_06v0_b` would have to stay between about +0.75 and +4.75 V, which does not fit between 0 and 3 V. A +-1 V swing centred at +1.75 V (Vgb 0.75 .. 2.75 V, +-1.8 %) does fit
  (`moscap_pair_windows.csv`, rows with `half_swing_V` 1.0). The better building block at low supply is therefore `cap_nmos_06v0_b` biased positive, as the IHP design did with its accumulation PMOS.
* Area for 1 pF at the high plateau: 460 um2 (`cap_*_06v0`), 464 um2 (`cap_nmos_06v0_b`), 457 um2 (`cap_pmos_06v0_b`), typical corner; +-10 % with the corner library.

## 6. Item 5: `ppolyf_u_1k`

Files: `data/res1k_sheet.csv`, `data/res1k_150k_design.csv`, `data/res1k_voltage.csv`. Driver `run_res.py`, testbench `tb_res.cir.in`.

* **Sheet resistance** of the body (`res1k_sheet.csv`, from two lengths at W = 10 um): 998 Ohm/sq typical 27 C (model 1000 at its 25 C reference), `res_ss` 1198, `res_ff` 799 at 27 C.
  Over temperature: typical 1072 (-40 C) / 998 (27 C) / 931 (125 C); full range of the resistor over all corners and -40 .. 125 C is 0.746 .. 1.290 of the typical 27 C value.
  The spec table (`6_Passive_Elements1.csv`): 800 / 1000 / 1200 Ohm/sq, TCR1 -1000 ppm/K (-1200 .. -800), VCR1 -200 ppm/V typical (`W > 3 um`). The model has TCR1 = -939 ppm/K, TCR2 = +2.51 ppm/K2.
  `ppolyf_u_1k_6p0` is identical to `ppolyf_u_1k` in every parameter (`sm141064.ngspice` lines 38782-38874) and gives the same numbers **[V]**.
* **Heads:** the model adds a 1 um head resistor on each end of 85.45 Ohm/sq (TC1 -7.92e-3, TC2 4.25e-5): 17 Ohm in total at W = 10 um, 85 Ohm at W = 2 um. The model's `r_dw` is 14.8 nm per side.
* **Voltage coefficient: not modelled.** `r_vc1 = r_vc2 = 0`; R is exactly constant from 0.1 V to 5.5 V across (`res1k_voltage.csv`, ratio 1.000000). The foundry spec says -200 ppm/V typical, i.e. -0.1 % at 5 V; add it by hand if a loop depends on it.
* **Mismatch: none in the PDK.** The body resistor of `ppolyf_u_1k` has no `mis_r` / `sw_stat_mismatch` term, unlike `ppolyf_u` etc. (`sm141064.ngspice` lines 38782-38812, compare 38738) **[V]**, and
  `res_statistical_par` sets all `mc_rsh_*`, `mc_dw_*`, `mc_rt_*` of the 1k resistor to 0, so even global Monte Carlo (`sw_stat_global`) gives no resistor variation **[V]** (lines 47010-47040). The foundry docs give no
  resistor matching figure (only "1 % for adjacent 1 pF MIM capacitors"). A Monte Carlo run with `sw_stat_mismatch = 1` sees **identical** resistors. If a resistor mismatch figure is needed it has to be assumed
  **[U]** (the owner or the foundry has to supply it); the matching layout rules of the manual (MP.1 .. MP.13, `drm_10_6_2.rst`: identical layout, close placement, one dummy row, same bias, minimum dimension 2 to 3 times the rule) apply.
* **Layout rules** (KLayout deck `hres.rb`): minimum resistor width 1 um (HRES.2), space 0.4 um (HRES.1, .3), resistor mark overlap 0.4 um, space to COMP 0.3 um, space to unrelated poly 0.3 um. For matching use W >= 2 .. 3 um (MP.9).
* **150 kOhm in four segments in series** (37.5 kOhm each at 27 C typical; body length `L` is the drawn length between the heads; simulated total 150.00 kOhm; `res1k_150k_design.csv`):

| W (um) | L per segment (um) | total body length (um) | body area (um2) |
| --- | --- | --- | --- |
| 1 | 36.29 | 145.2 | 145 |
| **2** | **73.86** | 295.4 | 591 |
| **3** | **111.43** | 445.7 | 1337 |
| 4 | 149.00 | 596.0 | 2384 |
| 6 | 224.14 | 896.6 | 5379 |

  Total over all resistor corners and -40 .. 125 C: 111.9 .. 193.4 kOhm (0.746 .. 1.290); typical -40 C 161.3 kOhm, 125 C 139.8 kOhm. Recommended: W = 2 um (twice the minimum width,
  MP.9) for the shared unit cell; 3 um if the area allows (1337 um2 against 591 um2, plus contacts, spaces and dummies). The model has no width-dependent tolerance beyond `r_dw`, so it cannot tell W = 1 from W = 2 um apart in matching. **[U]** whether the unit cell of 150 kOhm in four segments fits the area of a pad: not assessed (needs the layout sessions).

## 7. Item 6: how a Monte Carlo run sees mismatch on a pair (five lines)

Testbench `tb_mismatch.cir.in`, driver `run_mismatch.py`, result `data/mismatch_pair.csv` (400 runs per case, `setseed 11`, reproducible). **[V]**

```
.include /foss/pdks/gf180mcuD/libs.tech/ngspice/design.ngspice      * (1) sets sw_stat_mismatch=0 ...
.param sw_stat_mismatch=1                                           * (2) ... so switch it on AFTER the include (before it, it is overridden and nothing varies)
.lib /foss/pdks/gf180mcuD/libs.tech/ngspice/sm141064.ngspice typical * (3) any MOS corner; every corner library already includes the mismatch library `fets_mm`
x1 d1 g 0 0 nfet_06v0 w=40u l=1u nf=4    * (4) W is the total width; mismatch follows W*L, so give the real total and fingers; with m use m=N par=N, never m alone
.control  setseed 11  ...  repeat/while: reset ; op (or dc/tran) ; save the result   * (5) `reset` before each run redraws the random numbers; without it every run is identical
```

Evidence (`data/mismatch_pair.csv`, sigma of the threshold difference of an identical pair, W/L in um):

| Case | sigma(dVth) simulated (mV) | expected (mV) | note |
| --- | --- | --- | --- |
| NMOS 10/1, nf 1 | 4.46 | 4.60 | expected = par_vth * 1e-6 / sqrt((L - par_l) * (W - par_w)), model parameters of `fets_mm` (NMOS par_vth 11.55 mV um, par_l 0.4 um, par_w -0.5 um) |
| NMOS 40/1, nf 1 and nf 4 | 2.27, 2.27 | 2.34 | `nf` does not matter, only the total W |
| NMOS 10/4 | 1.82 | 1.88 | |
| NMOS 10/1 with `m=4` | 4.46 | 4.60 (m ignored) | `m` does not reduce mismatch: same as `m=1` |
| NMOS 10/1 with `m=4 par=4` | 2.23 | 2.30 | `par` does: sigma halves |
| NMOS 10/1, `sw_stat_mismatch=0` | 0.00 | | no variation |
| PMOS 10/1, 40/1 (nf 1, nf 4) | 3.78, 1.92, 1.92 | 3.90, 1.98 | PMOS par_vth 10.51 mV um, also mobility mismatch par_k = 0.00517 (NMOS 0) |

Deviation of the simulated from the expected value is within the 400-run statistical error (3.5 %). `fet_mc_skew`, `res_mc_skew` and `cap_mc_skew` act on global variation only
(`docs/analog/model_parameters/HV/HV_4_1.rst`). Resistors and capacitors have no mismatch in this PDK (section 6, section 5).
Note: the statement in `docs/launch/COMMON_RULES.md` that the mismatch model "ignores the multiplier `m`: use fingers `nf`" is confirmed; `m` with `par = m` also works.

## 8. Acceptance checks

| Check | Command | Output | Result |
| --- | --- | --- | --- |
| Item 1: one CSV per device, 4 L, all corners, 3 temperatures | `python3 testbenches/devices/run_mos.py` | `data/nfet_06v0_*.csv`, `data/pfet_06v0_*.csv` | pass (120 runs; the one empty cell: PMOS L = 4 um at 10 uA/um is not reachable below 3.3 V gate drive in the slow corner, `density_table` has 293 instead of 300 rows) |
| Item 1: model against the manual's spec table | `run_limits_check.py` | `data/model_vs_manual.csv` | pass, within the spec limits in all corners |
| Item 2: limits from the manual | read, cited per row | section 3 | pass **[V]** by reading |
| Item 3: `_dss` against plain, sizes of the pad | `run_dss.py` | `data/dss_*.csv` | pass (180 DC runs x 2 sweeps, 48 capacitance runs) |
| Item 4: C(V), -5.5 .. 5.5 V; pair variation +-2 V | `run_moscap.py` | `data/moscap_*.csv` | pass; **the IHP +-3 % is not reproduced by a symmetric pair** (section 5) |
| Item 5: Rsh, TC, VC, mismatch, 150 kOhm in four segments | `run_res.py` | `data/res1k_*.csv` | pass; VC and mismatch **not modelled in the PDK** (section 6) |
| Item 6: five-line recipe | `run_mismatch.py` | `data/mismatch_pair.csv` | pass, sigma within 3.5 % of the model's own Pelgrom value |
| Reproducibility | `testbenches/devices/run_all.sh`, then `git diff --stat` | the CSVs | pass: a second run changes no CSV (checked for all drivers after the seed fix, 2026-12-01) |

## 9. Open problems and things not done

* Mismatch sigma for `ppolyf_u_1k` is not available (section 6); the schematic sessions have to assume one or ask the foundry.
* The IHP Miller pair's +-3 % is not reproduced (section 5); the swing it needs does not fit a 3.0 V supply in a symmetric arrangement.
* The `_dss` simulation is DC and drain capacitance only; the transient behaviour of the output stage with the pad is the output pad session's job. No simulation of reverse conduction (source and drain swapped) was done.
* Operating-point self-heating is not modelled; the DC sweeps of the 296 um NMOS reach 100 mA and more.
* The manual folder commit of `google/gf180mcu-pdk` was not recorded (shallow sparse clone, 2026-12-01).
* Hot-carrier lifetime at 5.5 V for L = 0.7 .. 1 um is not quantified by the PDK (no aging model, no HCI tables found in the manual); the manual's guidance is qualitative.

## 10. Rerun everything

```
cd /home/user/gf180_cm_ip__single2diff2single
pip install --break-system-packages docopt-ng ; export USER=root ; source .designinit
testbenches/devices/run_all.sh        # about 5 minutes on 4 cores; writes docs/migration/g1-devices/data/*.csv
```
