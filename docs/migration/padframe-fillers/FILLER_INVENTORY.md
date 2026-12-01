# Filler inventory of the generated pad frame

Source: `magic/gf180mcu_padframe.mag` of `tatzelbrumm/gf180mcu_ocd_chipalooza`, branch `custom_padframe` @ `c66d733`, as built by
`make clean-config config padframe` (unchanged config); parsed by `inventory.py` (in the notes folder on `sudel_buecher`).
Positions in chip um along the side (x for bottom/top, y for left/right); 'below/left gap' is the filler run on the lower-coordinate side.
Every gap is 9 x fill10 + fill5 (95 um, left/right) or 12 x fill10 + fill5 + 2 x fill1 (127 um, bottom/top), except at the corners
(extra fill1) and where marked **brk**: there the gap holds a `brk5` ring break (power-domain split), which must stay; 90 um of it can go.

'Max width alone' = 75 + both gaps (neighbours unmoved, both gaps taken whole); two neighbouring wide pads must split the gap between them.

| Side | Pad | Cell | from | to | gap below/left | gap above/right | max width alone |
| --- | --- | --- | ---: | ---: | ---: | ---: | ---: |
| bottom | SDO | bi_24t | 488 | 563 | 133 | 192 | 400 |
| bottom | SDI | in_c | 690 | 765 | 192 | 192 | 459 |
| bottom | CSB | in_c | 892 | 967 | 192 | 192 | 459 |
| bottom | SCK | in_c | 1094 | 1169 | 192 | 192 | 459 |
| bottom | clk | in_c | 1296 | 1371 | 192 | 192 | 459 |
| bottom | vddd_0 | vdd | 1498 | 1573 | 192 | 127 | 394 |
| bottom | vddd_1 | vdd | 1700 | 1775 | 127 | 127 | 329 |
| bottom | gpio_0 | bi_24t | 1902 | 1977 | 127 | 192 | 394 |
| bottom | gpio_1 | bi_24t | 2104 | 2179 | 192 | 192 | 459 |
| bottom | gpio_2 | bi_24t | 2306 | 2381 | 192 | 192 | 459 |
| bottom | gpio_3 | bi_24t | 2508 | 2583 | 192 | 192 | 459 |
| bottom | gpio_4 | bi_24t | 2710 | 2785 | 192 | 192 | 459 |
| bottom | gpio_5 | bi_24t | 2912 | 2987 | 192 | 192 | 459 |
| bottom | gpio_6 | bi_24t | 3114 | 3189 | 192 | 192 | 459 |
| bottom | gpio_7 | bi_24t | 3316 | 3391 | 192 | 199 | 466 |
| right | vdd5v0_0 | dvdd | 457 | 532 | 102 | 95 **brk** | 267 |
| right | vdd3v3_0 | vdd | 627 | 702 | 95 **brk** | 95 | 260 |
| right | vdd3v3_1 | vdd | 797 | 872 | 95 | 95 | 265 |
| right | s1_an_0 | asig_5p0 | 967 | 1042 | 95 | 95 | 265 |
| right | s1_an_1 | asig_5p0 | 1137 | 1212 | 95 | 95 | 265 |
| right | s2_an_0 | asig_5p0 | 1307 | 1382 | 95 | 95 | 265 |
| right | s2_an_1 | asig_5p0 | 1477 | 1552 | 95 | 95 | 265 |
| right | vss5v0_0 | dvss | 1647 | 1722 | 95 | 95 | 265 |
| right | s3_an_0 | asig_5p0 | 1817 | 1892 | 95 | 95 | 265 |
| right | s3_an_1 | asig_5p0 | 1987 | 2062 | 95 | 95 | 265 |
| right | s4_an_0 | asig_5p0 | 2157 | 2232 | 95 | 95 | 265 |
| right | s4_an_1 | asig_5p0 | 2327 | 2402 | 95 | 95 | 265 |
| right | vss3v3_0 | vss | 2497 | 2572 | 95 | 95 | 265 |
| right | s5_an_0 | asig_5p0 | 2667 | 2742 | 95 | 95 | 265 |
| right | s5_an_1 | asig_5p0 | 2837 | 2912 | 95 | 95 | 265 |
| right | s6_an_0 | asig_5p0 | 3007 | 3082 | 95 | 95 | 265 |
| right | s6_an_1 | asig_5p0 | 3177 | 3252 | 95 | 95 | 265 |
| right | vss3v3_1 | vss | 3347 | 3422 | 95 | 95 | 265 |
| right | s7_an_0 | asig_5p0 | 3517 | 3592 | 95 | 95 | 265 |
| right | s7_an_1 | asig_5p0 | 3687 | 3762 | 95 | 95 | 265 |
| right | s8_an_0 | asig_5p0 | 3857 | 3932 | 95 | 95 | 265 |
| right | vss5v0_1 | dvss | 4027 | 4102 | 95 | 95 | 265 |
| right | s9_an_0 | asig_5p0 | 4197 | 4272 | 95 | 95 | 265 |
| right | s9_an_1 | asig_5p0 | 4367 | 4442 | 95 | 95 | 265 |
| right | s9_an_2 | asig_5p0 | 4537 | 4612 | 95 | 103 | 273 |
| top | vss3v3_2 | vss | 488 | 563 | 133 | 127 | 335 |
| top | s10_an_0 | asig_5p0 | 690 | 765 | 127 | 127 | 329 |
| top | vdd5v0_2 | dvdd | 892 | 967 | 127 | 127 | 329 |
| top | vdd5v0_1 | dvdd | 1094 | 1169 | 127 | 127 | 329 |
| top | vss5v0_3 | dvss | 1296 | 1371 | 127 | 127 | 329 |
| top | analog_3 | asig_5p0 | 1498 | 1573 | 127 | 127 | 329 |
| top | analog_2 | asig_5p0 | 1700 | 1775 | 127 | 127 | 329 |
| top | analog_1 | asig_5p0 | 1902 | 1977 | 127 | 127 | 329 |
| top | analog_0 | asig_5p0 | 2104 | 2179 | 127 | 127 | 329 |
| top | vss5v0_2 | dvss | 2306 | 2381 | 127 | 127 | 329 |
| top | gpio_11 | bi_24t | 2508 | 2583 | 127 | 192 | 394 |
| top | gpio_10 | bi_24t | 2710 | 2785 | 192 | 192 | 459 |
| top | gpio_9 | bi_24t | 2912 | 2987 | 192 | 192 | 459 |
| top | gpio_8 | bi_24t | 3114 | 3189 | 192 | 192 | 459 |
| top | vdd3v3_2 | vdd | 3316 | 3391 | 192 | 134 | 401 |
| left | vss3v3_6 | vss | 457 | 532 | 102 | 95 **brk** | 267 |
| left | vdd3v3_4 | vdd | 627 | 702 | 95 **brk** | 95 | 260 |
| left | vdd3v3_3 | vdd | 797 | 872 | 95 | 95 | 265 |
| left | s18_an_1 | asig_5p0 | 967 | 1042 | 95 | 95 | 265 |
| left | s18_an_0 | asig_5p0 | 1137 | 1212 | 95 | 95 | 265 |
| left | s17_an_1 | asig_5p0 | 1307 | 1382 | 95 | 95 | 265 |
| left | s17_an_0 | asig_5p0 | 1477 | 1552 | 95 | 95 | 265 |
| left | vss3v3_5 | vss | 1647 | 1722 | 95 | 95 | 265 |
| left | **s16_an_1** | asig_out | 1817 | 1892 | 95 | 95 | 265 |
| left | **s16_an_0** | asig_in | 1987 | 2062 | 95 | 95 | 265 |
| left | **s15_an_1** | asig_5p0 | 2157 | 2232 | 95 | 95 | 265 |
| left | **s15_an_0** | asig_5p0 | 2327 | 2402 | 95 | 95 | 265 |
| left | vss5v0_5 | dvss | 2497 | 2572 | 95 | 95 | 265 |
| left | s14_an_1 | asig_5p0 | 2667 | 2742 | 95 | 95 | 265 |
| left | s14_an_0 | asig_5p0 | 2837 | 2912 | 95 | 95 | 265 |
| left | s13_an_1 | asig_5p0 | 3007 | 3082 | 95 | 95 | 265 |
| left | s13_an_0 | asig_5p0 | 3177 | 3252 | 95 | 95 | 265 |
| left | vss5v0_4 | dvss | 3347 | 3422 | 95 | 95 | 265 |
| left | s12_an_1 | asig_5p0 | 3517 | 3592 | 95 | 95 | 265 |
| left | s12_an_0 | asig_5p0 | 3687 | 3762 | 95 | 95 | 265 |
| left | s11_an_0 | asig_5p0 | 3857 | 3932 | 95 | 95 | 265 |
| left | vss3v3_4 | vss | 4027 | 4102 | 95 | 95 | 265 |
| left | s10_an_2 | asig_5p0 | 4197 | 4272 | 95 | 95 | 265 |
| left | vss3v3_3 | vss | 4367 | 4442 | 95 | 95 | 265 |
| left | s10_an_1 | asig_5p0 | 4537 | 4612 | 95 | 103 | 273 |
