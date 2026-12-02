# Enable test on the extracted netlist: diagnosis (session l2-input-pad, 2026-12-02)

Task (coordinator, 05:54): g2-input-pad's model `pexlincap` (extracted netlist with linear load capacitors) still
fails the enable test in 6 of 18 conditions ("Timestep too small" at the enable edge, one naming the pad's CDM
diode `d2#internal`), and the others show output common mode down to -16.9 V; the source netlist passes.

## Cause [V]

The deck's reference current `acc_iref` (`scripts/acceptance/iref_source.spice`, g1-test-decks) is ideal: "The
source is ideal (no compliance limit), so the pad decides the node voltage of out." While the pad is disabled
(t < 1 us) the switch TGN is open and nothing takes the 5 uA. The iref pin then sits at **13.5 kV**, in the source
netlist and in the extracted netlist alike. The check was `meas tran viref find v(iref) at=0.9u` on run_07's
testbench, which gave 1.35461e+04 V for both.

At the enable edge, iref collapses to about 1 V within the 5 ns edge. The extracted netlist has wiring capacitance
from iref to its neighbours: 25 fF and 17.3 fF to two internal nodes, 8.5 fF to the tree's diode net, 2.6 fF to vcm,
about 70 fF in all (`pex/gf180mcu_IOPadSingle2Diff.pex.spc`). The collapse kicks those nodes to tens of volts.
`save all` showed nodes down to -31.6 V, and in some corners the timestep collapses at the edge. The source netlist
has no wiring capacitance there, so the same 13.5 kV collapse goes unnoticed.

The extraction is right. The CDM diodes match the pad netlist (area 20p, pj 42u, `diode_nd2ps_06v0` /
`diode_pd2nw_06v0`). No net is floating or split (LVS match, check_conn 0 / 0).

## Fix (for g1-test-decks, not applied here)

Give `acc_iref` a compliance limit. A real slot reference is a PMOS mirror output and cannot rise above its supply:
its drain / n-well junction clamps it. Tested here as a junction from out to vsup in the testbench (after `Xir`):

```
Dclamp iref vslot dclamp_iref
.model dclamp_iref D(IS=1e-15 N=1)
```

Inside `acc_iref` that is `Dclamp out vsup dclamp_iref` plus the model line. The enabled state is unchanged: iref
sits at about 1 V there, far below vslot. Only the power-down tests see iref clamped instead of at 13.5 kV.

## Results [V]

Testbenches of the full deck's `enable_params` (18 conditions: vdd 3.0 / 5.5, mos ss / typ / ff, -40 / 27 / 125 C,
0.5 pF loads), run with `scripts/sim_l2/iref_clamp_diag.py`. Limit: t_on <= 3 us.

**No clamp, extracted netlist with linear loads** (CACE, `run_deck.py ... --model pexlin --tag en_full -p
enable_params`). This reproduces g2-input-pad's finding: runs with 3 values stopped at the edge, and Vc_min goes
down to -73.9 V:

| run | conditions | t_on (s) | Vc_max (V) | Vc_min (V) | Vd_end (V) | Iio_on (A) |
| --- | --- | --- | --- | --- | --- | --- |
| run_00 | corner_mos=ss temp=-40 vdd=3.0 | 0 | 0.000580094 | -0.0207148 |  |  |
| run_01 | corner_mos=typical temp=-40 vdd=3.0 | 7.84564E-07 | 5.22181 | -73.8849 | 0.500317 | 9.54247E-05 |
| run_02 | corner_mos=ff temp=-40 vdd=3.0 | 7.79073E-07 | 1.87812 | -16.906 | 0.500108 | 9.65367E-05 |
| run_03 | corner_mos=ss temp=-40 vdd=5.5 | 0 | 0.000571352 | -0.0210003 |  |  |
| run_04 | corner_mos=typical temp=-40 vdd=5.5 | 0 | 0.000631933 | -73.8274 |  |  |
| run_05 | corner_mos=ff temp=-40 vdd=5.5 | 0 | 0.000572969 | -16.8277 |  |  |
| run_06 | corner_mos=ss temp=27 vdd=3.0 | 0 | 0.000710524 | -11.5948 |  |  |
| run_07 | corner_mos=typical temp=27 vdd=3.0 | 7.91474E-07 | 0.263916 | -2.08538 | 0.500187 | 9.5571E-05 |
| run_08 | corner_mos=ff temp=27 vdd=3.0 | 7.85789E-07 | 0.35593 | -0.948384 | 0.50007 | 9.65805E-05 |
| run_09 | corner_mos=ss temp=27 vdd=5.5 | 0 | 0.000698652 | -11.5635 |  |  |
| run_10 | corner_mos=typical temp=27 vdd=5.5 | 1.10548E-06 | 2.03224 | -2.09114 | 0.499726 | 0.000103541 |
| run_11 | corner_mos=ff temp=27 vdd=5.5 | 1.16105E-06 | 2.11566 | -0.963329 | 0.499694 | 0.000105429 |
| run_12 | corner_mos=ss temp=125 vdd=3.0 | 8.28912E-07 | 0.228598 | -0.861842 | 0.500253 | 9.49796E-05 |
| run_13 | corner_mos=typical temp=125 vdd=3.0 | 8.22238E-07 | 0.328277 | -0.885201 | 0.500075 | 9.58005E-05 |
| run_14 | corner_mos=ff temp=125 vdd=3.0 | 6.89575E-07 | 0.185218 | -0.240462 | 0.50003 | 9.67393E-05 |
| run_15 | corner_mos=ss temp=125 vdd=5.5 | 1.09886E-06 | 1.9779 | -0.910525 | 0.499817 | 0.00010118 |
| run_16 | corner_mos=typical temp=125 vdd=5.5 | 1.12985E-06 | 1.97674 | -0.906832 | 0.499813 | 0.000102657 |
| run_17 | corner_mos=ff temp=125 vdd=5.5 | 8.55074E-07 | 0.453837 | -0.0463666 | 0.499798 | 0.000104425 |

**Clamp, extracted netlist with linear loads (`pexlin`): 18 of 18 finish** (t_on 1.11 .. 1.60 us; t_on is the time
from the enable edge until the differential output stays within 1 mV of its final value):

| run | conditions | t_on (s) | Vc_max (V) | Vc_min (V) | Vd_end (V) | Iio_on (A) |
| --- | --- | --- | --- | --- | --- | --- |
| run_00 | corner_mos=ss temp=-40 vdd=3.0 | 1.25174E-06 | 0.177558 | -0.0990967 | 0.501117 | 9.44496E-05 |
| run_01 | corner_mos=typical temp=-40 vdd=3.0 | 1.21707E-06 | 0.18583 | -0.0765224 | 0.500317 | 9.54248E-05 |
| run_02 | corner_mos=ff temp=-40 vdd=3.0 | 1.15049E-06 | 0.196288 | -0.0543927 | 0.500108 | 9.65367E-05 |
| run_03 | corner_mos=ss temp=-40 vdd=5.5 | 1.26535E-06 | 0.366331 | -0.0452567 | 0.499645 | 0.000102887 |
| run_04 | corner_mos=typical temp=-40 vdd=5.5 | 1.34283E-06 | 0.375869 | -0.0445635 | 0.499608 | 0.000104659 |
| run_05 | corner_mos=ff temp=-40 vdd=5.5 | 1.37503E-06 | 0.391977 | -0.0436058 | 0.499563 | 0.00010673 |
| run_06 | corner_mos=ss temp=27 vdd=3.0 | 1.33913E-06 | 0.19718 | -0.106651 | 0.500612 | 9.46832E-05 |
| run_07 | corner_mos=typical temp=27 vdd=3.0 | 1.29463E-06 | 0.205856 | -0.0855625 | 0.500187 | 9.5571E-05 |
| run_08 | corner_mos=ff temp=27 vdd=3.0 | 1.21426E-06 | 0.216683 | -0.0642424 | 0.50007 | 9.65806E-05 |
| run_09 | corner_mos=ss temp=27 vdd=5.5 | 1.25782E-06 | 0.434113 | -0.045101 | 0.499751 | 0.000101941 |
| run_10 | corner_mos=typical temp=27 vdd=5.5 | 1.42592E-06 | 0.44362 | -0.0446677 | 0.499726 | 0.000103541 |
| run_11 | corner_mos=ff temp=27 vdd=5.5 | 1.46552E-06 | 0.459987 | -0.0439672 | 0.499694 | 0.000105429 |
| run_12 | corner_mos=ss temp=125 vdd=3.0 | 1.44792E-06 | 0.224665 | -0.118118 | 0.500253 | 9.49813E-05 |
| run_13 | corner_mos=typical temp=125 vdd=3.0 | 1.36853E-06 | 0.231821 | -0.0980001 | 0.500075 | 9.58022E-05 |
| run_14 | corner_mos=ff temp=125 vdd=3.0 | 1.1075E-06 | 0.237068 | -0.0630701 | 0.50003 | 9.67411E-05 |
| run_15 | corner_mos=ss temp=125 vdd=5.5 | 1.54822E-06 | 0.499942 | -0.0449146 | 0.499817 | 0.000101182 |
| run_16 | corner_mos=typical temp=125 vdd=5.5 | 1.59889E-06 | 0.506905 | -0.0446152 | 0.499813 | 0.000102659 |
| run_17 | corner_mos=ff temp=125 vdd=5.5 | 1.59122E-06 | 0.514421 | -0.043955 | 0.499798 | 0.000104427 |

**Clamp, extracted netlist with the original `cap_nmos_06v0` loads (`pex`): 17 of 18 finish.** ss / -40 C / 5.5 V
stops at t = 0.44 ps on `vcm#branch`: the old MOS-capacitor stall at t = 0, independent of the enable edge.

| run | conditions | t_on (s) | Vc_max (V) | Vc_min (V) | Vd_end (V) | Iio_on (A) | ngspice |
| --- | --- | --- | --- | --- | --- | --- | --- |
| run_00 | corner_mos=ss temp=-40 vdd=3.0 | 1.25368E-06 | 0.177998 | -0.0997979 | 0.501117 | 9.44496E-05 |  |
| run_01 | corner_mos=typical temp=-40 vdd=3.0 | 1.22034E-06 | 0.18629 | -0.0767872 | 0.500317 | 9.54248E-05 |  |
| run_02 | corner_mos=ff temp=-40 vdd=3.0 | 1.15702E-06 | 0.196773 | -0.0547788 | 0.500108 | 9.65367E-05 |  |
| run_03 | corner_mos=ss temp=-40 vdd=5.5 | 0 | 0 | 0 |  |  | Timestep too small; time = 4.39453e-13, timestep = 6.25e-21: trouble with node "vcm#branch |
| run_04 | corner_mos=typical temp=-40 vdd=5.5 | 1.33376E-06 | 0.3768 | -0.0447031 | 0.499608 | 0.000104659 |  |
| run_05 | corner_mos=ff temp=-40 vdd=5.5 | 1.36852E-06 | 0.392935 | -0.0437375 | 0.499563 | 0.00010673 |  |
| run_06 | corner_mos=ss temp=27 vdd=3.0 | 1.34095E-06 | 0.19767 | -0.107441 | 0.500612 | 9.46832E-05 |  |
| run_07 | corner_mos=typical temp=27 vdd=3.0 | 1.29798E-06 | 0.206365 | -0.086156 | 0.500187 | 9.5571E-05 |  |
| run_08 | corner_mos=ff temp=27 vdd=3.0 | 1.22187E-06 | 0.217218 | -0.0647468 | 0.50007 | 9.65806E-05 |  |
| run_09 | corner_mos=ss temp=27 vdd=5.5 | 1.22246E-06 | 0.435177 | -0.045246 | 0.499751 | 0.000101941 |  |
| run_10 | corner_mos=typical temp=27 vdd=5.5 | 1.41565E-06 | 0.444716 | -0.0448096 | 0.499726 | 0.000103541 |  |
| run_11 | corner_mos=ff temp=27 vdd=5.5 | 1.45873E-06 | 0.461121 | -0.0441034 | 0.499694 | 0.000105429 |  |
| run_12 | corner_mos=ss temp=125 vdd=3.0 | 1.44944E-06 | 0.22522 | -0.119073 | 0.500253 | 9.49813E-05 |  |
| run_13 | corner_mos=typical temp=125 vdd=3.0 | 1.37261E-06 | 0.232394 | -0.0987725 | 0.500075 | 9.58022E-05 |  |
| run_14 | corner_mos=ff temp=125 vdd=3.0 | 1.05957E-06 | 0.237653 | -0.0636571 | 0.50003 | 9.67411E-05 |  |
| run_15 | corner_mos=ss temp=125 vdd=5.5 | 1.5333E-06 | 0.501158 | -0.0450586 | 0.499817 | 0.000101182 |  |
| run_16 | corner_mos=typical temp=125 vdd=5.5 | 1.59111E-06 | 0.508142 | -0.0447534 | 0.499813 | 0.000102659 |  |
| run_17 | corner_mos=ff temp=125 vdd=5.5 | 1.5855E-06 | 0.515679 | -0.0440921 | 0.499798 | 0.000104427 |  |


**Clamp, source netlist: 18 of 18 finish** (t_on 0.81 .. 1.06 us):

| run | conditions | t_on (s) | Vc_max (V) | Vc_min (V) | Vd_end (V) | Iio_on (A) | ngspice |
| --- | --- | --- | --- | --- | --- | --- | --- |
| run_00 | corner_mos=ss temp=-40 vdd=3.0 | 8.11167E-07 | 0.132912 | -0.0251149 | 0.501105 | 9.449E-05 |  |
| run_01 | corner_mos=typical temp=-40 vdd=3.0 | 8.14173E-07 | 0.143107 | -0.0141767 | 0.500314 | 9.54193E-05 |  |
| run_02 | corner_mos=ff temp=-40 vdd=3.0 | 8.18268E-07 | 0.155749 | -0.00656343 | 0.500102 | 9.64757E-05 |  |
| run_03 | corner_mos=ss temp=-40 vdd=5.5 | 8.90004E-07 | 0.298366 | -0.00578586 | 0.499647 | 0.000102994 |  |
| run_04 | corner_mos=typical temp=-40 vdd=5.5 | 8.85521E-07 | 0.314644 | -0.00575949 | 0.499608 | 0.000104679 |  |
| run_05 | corner_mos=ff temp=-40 vdd=5.5 | 8.83765E-07 | 0.336243 | -0.00580054 | 0.499561 | 0.000106647 |  |
| run_06 | corner_mos=ss temp=27 vdd=3.0 | 8.59861E-07 | 0.148892 | -0.0400816 | 0.500607 | 9.47407E-05 |  |
| run_07 | corner_mos=typical temp=27 vdd=3.0 | 8.62035E-07 | 0.158861 | -0.0312382 | 0.500187 | 9.55831E-05 |  |
| run_08 | corner_mos=ff temp=27 vdd=3.0 | 8.65655E-07 | 0.17137 | -0.0290246 | 0.500067 | 9.65393E-05 |  |
| run_09 | corner_mos=ss temp=27 vdd=5.5 | 9.65982E-07 | 0.386555 | -0.00606196 | 0.499754 | 0.000102046 |  |
| run_10 | corner_mos=typical temp=27 vdd=5.5 | 9.58568E-07 | 0.402433 | -0.0060283 | 0.499728 | 0.000103565 |  |
| run_11 | corner_mos=ff temp=27 vdd=5.5 | 9.53987E-07 | 0.423958 | -0.00611242 | 0.499694 | 0.000105358 |  |
| run_12 | corner_mos=ss temp=125 vdd=3.0 | 9.396E-07 | 0.170986 | -0.0863348 | 0.500251 | 9.50549E-05 |  |
| run_13 | corner_mos=typical temp=125 vdd=3.0 | 9.28712E-07 | 0.17888 | -0.0726122 | 0.500077 | 9.58306E-05 |  |
| run_14 | corner_mos=ff temp=125 vdd=3.0 | 9.01284E-07 | 0.186963 | -0.0412388 | 0.50003 | 9.67174E-05 |  |
| run_15 | corner_mos=ss temp=125 vdd=5.5 | 1.05508E-06 | 0.452764 | -0.00649291 | 0.499817 | 0.000101289 |  |
| run_16 | corner_mos=typical temp=125 vdd=5.5 | 1.03597E-06 | 0.45962 | -0.00649193 | 0.499816 | 0.000102689 |  |
| run_17 | corner_mos=ff temp=125 vdd=5.5 | 1.00321E-06 | 0.463718 | -0.00708109 | 0.4998 | 0.000104367 |  |


Reading [I]: with the clamp, the layout's enable time is 1.06 .. 1.60 us against 0.81 .. 1.06 us for the source (3 us
limit). The output common-mode glitch is -0.12 .. +0.52 V against -0.09 .. +0.46 V. The final differential output is
0.4996 .. 0.5011 V and the ring current 94 .. 107 uA, the same as the source.

## Commands

```
M=macros/gf180mcu_IOPadSingle2Diff
python3 scripts/acceptance/run_deck.py $M/verification/acceptance/gf180mcu_IOPadSingle2Diff.yaml --model pexlin --tag en_full -p enable_params -j 6
R=$(ls -d $M/verification/acceptance/_work/pexlin_en_full/runs/*/parameters/enable_params)
python3 $M/scripts/sim_l2/iref_clamp_diag.py $R $M/verification/acceptance/models/diag/gf180mcu_IOPadSingle2Diff_pex_lincl.spice <out>/pexlin_clamp
python3 $M/scripts/sim_l2/iref_clamp_diag.py $R $M/verification/gf180mcu_IOPadSingle2Diff/pex/gf180mcu_IOPadSingle2Diff_pex.spice <out>/pex_clamp
python3 $M/scripts/sim_l2/iref_clamp_diag.py $R <source netlist, e.g. $M/verification/acceptance/_work/src_typ/netlist/schematic/gf180mcu_IOPadSingle2Diff.spice> <out>/src_clamp
python3 $M/scripts/sim_l2/iref_clamp_diag.py $R <netlist> <out> --noclamp      # without the clamp
```
