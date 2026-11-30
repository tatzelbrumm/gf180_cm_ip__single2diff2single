# Verification report (verify_slot16.py)

## XOR: slot16_with_art.gds with the art cells deleted vs slot16_wrapper.gds (top cell slot16_wrapper)

XOR polygons over 14 layer/datatypes: **0**

## DRC (PDK run_drc.py --variant=D, density and antenna on)

- without the art: ['DCF.1b', 'M1.4', 'M2.4', 'M3.4', 'M4.4', 'M5.4', 'MT.3', 'PL.8']
- with the art: ['DCF.1b', 'M1.4', 'M2.4', 'M3.4', 'M4.4', 'M5.4', 'MT.3', 'PL.8']
- **rules newly violated because of the art: []**
- marker count changes (original, merged): {}

## Dummy fill inside the art boxes (harness fill_all.rb)

### with_markers

| art | COMP | Poly2 | Metal1 | Metal2 | Metal3 | Metal4 | Metal5 |
|---|---|---|---|---|---|---|---|
| aloisius | 0 (0.0 um2) | 0 (0.0 um2) | 0 (0.0 um2) | 0 (0.0 um2) | 0 (0.0 um2) | 0 (0.0 um2) | 0 (0.0 um2) |
| papst_text | 6 (119.8 um2) | 0 (0.0 um2) | 0 (0.0 um2) | 0 (0.0 um2) | 0 (0.0 um2) | 0 (0.0 um2) | 0 (0.0 um2) |

### control_no_markers

| art | COMP | Poly2 | Metal1 | Metal2 | Metal3 | Metal4 | Metal5 |
|---|---|---|---|---|---|---|---|
| aloisius | 477 (11169.3 um2) | 320 (9092.8 um2) | 2078 (8046.7 um2) | 1994 (7714.5 um2) | 2401 (9346.9 um2) | 1362 (5245.6 um2) | 874 (3370.4 um2) |
| papst_text | 256 (5567.1 um2) | 256 (6969.2 um2) | 1791 (6775.8 um2) | 1791 (6779.7 um2) | 1790 (6780.2 um2) | 410 (1501.0 um2) | 265 (966.5 um2) |
