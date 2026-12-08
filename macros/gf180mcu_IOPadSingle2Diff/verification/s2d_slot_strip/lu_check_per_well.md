# python3 -I scripts/l2_slot/lu_check.py --per-well layout/klayout/s2d_slot_strip.gds.gz  (799ce305)
| region | rule | max distance to its tap (um; MV <= 15) | LU.7 tap contacts / gate area (>= 3 %) |
| --- | --- | --- | --- |
| n-well 1 (164.6, 5.4; 21.0 x 20.3 um) | LU.4 | 9.36 (ok) | 3.4 % (ok) |
| n-well 2 (126.5, 34.9; 53.5 x 4.2 um) | LU.4 | 1.24 (ok) | 21.7 % (ok) |
| n-well 3 (4.9, 51.2; 12.6 x 5.2 um) | LU.4 | 1.84 (ok) | 15.5 % (ok) |
| n-well 4 (111.4, 51.2; 12.6 x 5.2 um) | LU.4 | 1.84 (ok) | 15.5 % (ok) |
| n-well 5 (128.6, 43.1; 13.7 x 13.9 um) | LU.4 | 5.32 (ok) | 8.4 % (ok) |
| n-well 6 (4.9, 58.1; 12.6 x 5.2 um) | LU.4 | 1.84 (ok) | 15.5 % (ok) |
| n-well 7 (111.4, 58.1; 12.6 x 5.2 um) | LU.4 | 1.84 (ok) | 15.5 % (ok) |
| n-well 8 (146.1, 43.1; 42.3 x 22.4 um) | LU.4 | 9.64 (ok) | 3.2 % (ok) |
| n-well 9 (128.6, 60.4; 15.7 x 5.2 um) | LU.4 | 2.10 (ok) | 27.0 % (ok) |
| n-well 10 (19.1, 45.6; 20.3 x 20.8 um) | LU.4 | 8.93 (ok) | 4.0 % (ok) |
| n-well 11 (89.4, 45.6; 20.3 x 20.8 um) | LU.4 | 8.93 (ok) | 4.0 % (ok) |
| substrate | LU.3 | 11.30 (ok) | 6.9 % (ok) |

**Verdict:** LU.3 / LU.4 (rules, MV <= 15 um): 0 over the limit; 0 without a tap in the region. LU.7* (guideline, Design Manual 14.3.1, > 3 %): 0 below 3 %.
