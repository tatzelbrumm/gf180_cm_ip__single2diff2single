# Run log: session l1-pmos-arrays (gf180mcuD migration)

Design branch: `claude/l1-pmos-arrays` of `tatzelbrumm/gf180_cm_ip__single2diff2single`.

## 2026-12-01

- 15:00 Started from `migration` fa86b72; merged later owner changes (papst_text strip, low metals, Metal4 shield).
- 15:05 Container had no `klayout` binary (only the Python module) and Magic/netgen without Tcl: installed the
  KLayout 0.30.5 .deb from klayout.org plus Qt via apt (the Ubuntu mirror answered 503 at first, then worked);
  later ran `scripts/env/repair_setup.sh` from `migration` d20e6fe: KLayout 0.30.12, Magic 8.3.706, netgen 1.5.332.
- 15:15 Calibrated the DRC flow on PDK `pfet` PCells (W 20 L 1 nf 2, 6V): `sak-drc.sh -k -l macro` needs the
  file name equal to the top cell; the PCells without bulk tie give DF.13_MV (tap distance), as expected.
- 15:25 `g2-input-pad` / `g2-output-pad` device tables: tails now W 20 L 4 / L 6 nf 2 (larger than the pairs).
  Floorplan changed to: one column per unit, tub (own n-well) over a tail row with horizontal 5 um fingers.
- 15:33 First DRC: 736 x CO.7 (end S/D contact centred in the 0.44 um end region, 0.11 from the gate). Fixed in
  `fingers()`: end contacts 0.15 from the gate, as the PDK PCell. Second DRC: 0 violations.
- 15:35 KLayout LVS (PDK deck, combine=true): match first time. Negative test (labels u0_gp / u0_gn swapped)
  still matched with check_ports=false (`lvs_label_swap_check_ports_false.log` here); with check_ports=true it
  fails as it should. All LVS runs since with check_ports=true.
- 15:38 `pmos_build.py`: both cells DRC clean, LVS match, negative test fails. Pushed f5828cd.
- 15:41 to 17:00 all sessions stopped (account usage limit).
- 17:07 Merged `migration` 160eb85 (gf180prim library). Renamed own core `mos_array.py` to `pmos_draw.py`
  (l1-nmos-arrays has a different `mos_array.py`). Rebuilt and re-checked: same results. Pushed 15d88f3,
  coordinator informed for acceptance.
