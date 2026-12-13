# Verification report (verify_tughra.py)

## XOR: slot_with_sultan.gds with the art cells deleted vs slot_16_with_aloisius_papst.gds (top cell slot_16)

XOR polygons over 12 layer/datatypes: **0**

## DRC (PDK run_drc.py --variant=D, density and antenna on)

- without the art: ['DCF.1b', 'M1.4', 'M2.4', 'M3.4', 'M4.4', 'M5.4', 'MT.3', 'PL.8']
- with the art: ['DCF.1b', 'M1.4', 'M2.4', 'M3.4', 'M4.4', 'M5.4', 'MT.3', 'PL.8']
- **rules newly violated because of the art: []**
- marker count changes (original, merged): {}

## Dummy fill inside the art boxes (harness fill_all.rb)

### with_markers

| art | COMP | Poly2 | Metal1 | Metal2 | Metal3 | Metal4 | Metal5 |
|---|---|---|---|---|---|---|---|
| tughra | 0 (0.0 um2) | 0 (0.0 um2) | 0 (0.0 um2) | 0 (0.0 um2) | 0 (0.0 um2) | 0 (0.0 um2) | 0 (0.0 um2) |

### control_no_markers

| art | COMP | Poly2 | Metal1 | Metal2 | Metal3 | Metal4 | Metal5 |
|---|---|---|---|---|---|---|---|
| tughra | 294 (6872.6 um2) | 1 (31.4 um2) | 30 (120.0 um2) | 30 (120.0 um2) | 781 (2999.2 um2) | 1148 (4393.0 um2) | 1002 (3876.0 um2) |
