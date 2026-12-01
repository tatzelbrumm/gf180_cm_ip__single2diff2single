# RUNLOG of the session g2-slot (gf180mcuD migration)

Design repository `tatzelbrumm/gf180_cm_ip__single2diff2single`, branch `claude/g2-slot` (from `migration` at
`18a380e`). Task: `docs/launch/G2_slot_TASK.md` on `migration`. Tool outputs cited here are copied next to this file
(`outputs/`) at each milestone; the design branch keeps them in `docs/migration/g2-slot/results/`.

## 2026-12-01

**15:00 Setup.** Branch `claude/g2-slot` fast-forwarded to `migration` `18a380e`. `pip install --break-system-packages
docopt-ng`, `export USER=root`. Read only, cloned anonymously to `/home/user/ref`: IHP design (`claude/c4-replica-bias`),
`sg13cmos5l_cm_slot7`, harness fork (`custom_padframe`), `gf180_cm_slot16`, harness IP `gf180mcu_ocd_ip__analog_switches`
(`c21d8c0`) and `gf180mcu_ocd_ip__biasgen` (`96a93f8`).

**15:05 Interface facts (verified).** slot_16 pins read from `gf180_cm_slot16` `final/gds/slot_16.gds` with KLayout (63
labels; the 13 pad nets on 42/10 at x = 2.24 um). Pads' supplies from the harness padframe template
(`scripts/gf180mcu_padframe_template.v` lines 112-131): DVDD = vdd5v0, DVSS = vss5v0, VDD = vddd, VSS = vss3v3. Harness
document (`doc/gf180mcu_chipalooza_harness.pdf`, via pdftotext): per-slot power gates on vdd5v0 and vdd3v3 (< 1 Ohm),
one continuous 5 V domain, grounds not separate.

**15:10 INTERFACE.md pushed** (`docs/migration/g2-slot/INTERFACE.md`); coordinator and both pad sessions messaged.
Decision: all slot analog on vdd_5v0 (= the ring behind the gate); en_3v3 made from the 5 V domain; pads must switch off
on en_3v3 low alone (both enables ~0 V when the slot is unpowered).

**15:15 OA core.** IHP `oa_core_pd` (from `bias_tree_pd/netlist/source/bias_ref_pd.spice`) ported to nfet/pfet_06v0.
Failures and fixes: param name `ln` collides with the function ln() (renamed); M10 at 180 um exceeds the 100 um bin (unit
finger 10 -> 5 um). First OP 2.69 uA: triode pair MCS/MCL L 30 -> 17.5 um gives 4.96 uA. Corner sweep (60 points)
showed headroom failure at 3.0 V in ss / fs: 1.74 uA at ss / -40 C / 3.0 V (stacked PMOS diodes need 2 V_SG). PMOS unit
2u/8u -> 4u/4u, cascodes 0.5u/2u -> 1u/1u: ss / -40 / 3.0 V within 1.4 % of its 5.5 V value.

**15:25 Distribution.** First version as IHP (NMOS input diode, NMOS -> PMOS remirror, PMOS outputs, PMOS series
switch): outputs rose 5 % from 3.0 to 5.5 V (channel-length modulation of NM and PO with V_DS following vdd).
Restructured: outputs are cascoded legs of the selected core's own PMOS mirror (one OA leg + one BG leg per output,
drains joined); selection = which core is enabled. Supply dependence 0.3 .. 1.4 %. Spare output dropped for area.

**15:30 Replica bias.** IHP `pad_ref_rb` (tree, vcm_rb, vref_s2d_rb, bypass) ported 1:1 to 6 V devices (provisional
until the pads publish). `cap_nmos_06v0` has 0.26 fF/um2 at 0.5 V (model formula) -> bypass as `cap_nmos_06v0_b`.

**15:35 DEVICES.md v1 pushed**, area estimate: about 28k um2 for 17k um2 under the art; proposal (bypass capacitors
and switches outside the box) sent to the coordinator.

**15:40 Simulation driver bug.** `simlib.header()` started the deck with `.include design.ngspice`, which ngspice
takes as the title line, so design.ngspice was not read. Fixed (title line added); spot checks identical to 4 digits
(its parameters equal the library defaults), all sweeps rerun anyway.

**15:45 Control and top.** `s16_ctrl` (behavioural mode decoder, harness `analog_switch_small` / `sw_lvl_shift` as
stand-ins, 6 V inverters for en_3v3), `slot_16`, behavioural pads. Convergence: (1) behavioural `.func` with node
arguments is not allowed in ngspice; (2) a loop of 0 V same-net sources between testbench and slot; (3) discontinuous
B-sources (smoothed); (4) nonlinear MOS-capacitor model at the enable edge: `.option rshunt` needed. rshunt = 1e10
moved vcm by 160 mV at ss / 3.0 V: the replica's averaging node m (three PMOS diodes in series) sits in deep
subthreshold with 6 V devices at a 3.0 V ring, picoamps move it. rshunt = 1e12 gives 0.950 V (block alone 0.945 V).
Recorded as a design weakness (junction leakage at 125 C).

**15:50 Bandgap.** ClassABBiasBG ported to 6 V devices, ppolyf_u_1k, branch current 5 uA (resistors halved). First
try: 5.26 uA but -9 % over temperature; R0 49.2 -> 34 um, R1 x 1.22: 4.88 .. 5.03 uA over -40 .. 125 C (typical, 3.3 V).
