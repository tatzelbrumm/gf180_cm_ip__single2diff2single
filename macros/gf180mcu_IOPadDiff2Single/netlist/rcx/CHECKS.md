# Checks of the delivered bytes (4 Dec)

- Geometry: the cut `d2s_slot` is XOR-identical to `layout/klayout/d2s_slot.gds.gz` (7d37b47f); the delivered pad view
  is XOR-identical in every shape to `layout/klayout/gf180mcu_IOPadDiff2Single.gds.gz`, only labels on 36/0, 36/10
  and 81/10 differ (the harness pad view relabels the pins: `PAD` -> `pad`).
- LVS of the delivered bytes (Magic extraction without parasitics, `lvs_split.py`) against g2-output-pad's sheets on
  `migration` (XPS 40u nf 5): pad part, `d2s_slot` and both joined as `d2s_sys`: "Circuits match uniquely"
  (`lvs/*_vs_sheet.lvs.out`).
- Operating point, tt, 27 C, DVDD = VDD = 3.3 V, vinp / vinn 1.75 / 1.55 V, vref 1.65 V, 1 kOhm to vref, iref 5 uA:
  pad 1.75021 V (rcx) vs 1.74998 V (schematic d2s_sys); DVDD current 372.4 uA vs 370.4 uA.
- DVSS / VSS: in the full-RC netlist they are one net (MANIFEST.md, Magic's resistance mode ignores ISOSUB); no deck
  measure is affected (all benches tie both to 0 V, none reads the DVSS current). The C-coupled `*.pexc.spice` keeps
  them apart (the 8 ON / RN1 devices on DVSS, as in LVS).
