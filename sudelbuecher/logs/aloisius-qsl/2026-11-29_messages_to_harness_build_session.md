<!--
SPDX-FileCopyrightText: 2026 Christoph Maier
SPDX-License-Identifier: Apache-2.0
-->
# Messages sent from this session to the session "Chipalooza harness build"

Verbatim, taken by script from the `send_message` tool calls in the session transcript (the chat log lists these calls without their text).
All three were sent with the instruction not to start or change a run; each arrived there as a message from a peer session, not from the user.

## Message 1, sent 2026-11-29T21:24:20Z (priority `later`)

~~~~text
INFORMATION ONLY, sent at the user's request from the session "Calligraphy to GDS metal-layer art" (layout art for slot 16). Please do NOT start a minesweeping run, and do not change or push anything because of this message. The user will tell you himself when to run. No reply is needed.

What exists now: a slot 16 layout with art, built on your dummy slot.

- Where: repository tatzelbrumm/gf180_cm_ip__single2diff2single, branch art/aloisius-qsl, commit 66716ff8f4e30c7f6e3b489eabe86746c1939017, file gds/slot_16.gds (top cell slot_16, 733132 bytes, git blob ce0c0c7802083db6aa54ff2d49674a7eed2a0c36). The branch is main (e121c2c, the commit your run 3 pinned in s16_version) plus art/, gds/, ART_LAYERS.md, ART_NOTES.md. It is the only file named slot_16.gds in that tree.
- What it is: your dummies/slot_16/gds/slot_16.gds from custom_padframe (blob b147440a6763, byte-identical to the copy in run 3's dependencies/slot_16/gds/) with two cells added as instances in slot_16: aloisius_art at (70.0, 103.2) um and papst_text at (232.0, 187.7) um. Nothing else is changed: XOR against the dummy with the two art cells removed is 0 on all layers, so the pad-side pins and their 2 um stubs are exactly yours.
- The art: floating metal, no vias, no labels. aloisius_art uses Metal1 to Metal5 (137.2 x 206.4 um), papst_text Metal5 only (455.25 x 37.35 um). Each art cell carries PMNDMY (152/5) over its box and NDMY (111/5) tiles so that the fill stays out. The nearest pin stub is more than 40 um from the art.
- Checked in my container with KLayout only (PDK deck run_drc.py --variant=D with density and antenna, and filler_generation/fill_all.rb): no rule newly violated compared with the dummy alone (both show only the chip-level minimum-density rules); the fill script puts no metal or poly dummy shapes into the two art boxes (19 + 6 COMP dummy squares remain in the gaps between the NDMY tiles). Report: art/slot_16_verify_report.md on that branch.
- NOT tested: anything with Magic. I have no GF180 Magic PDK here, so "gds read" of this file, make projects-gds, gds-prefill and gds-final have not been run with it. Things that differ from the plain dummy and could matter there: the file has a hierarchy (slot_16 with two subcells, which Magic will prefix), staircase polygons on a 0.05 um grid with up to 4000 vertices each (about 730 kB), and the two marker layers.

Two ways to use it when the user asks for a run (his choice, not decided yet):
(a) as in item 3 of handoff/MINESWEEPING_NOTES.md, but copy this gds/slot_16.gds instead of the dummy to dependencies/slot_16/gds/slot_16.gds after make projects; or
(b) set s16_version in config.txt to branch art/aloisius-qsl and commit 66716ff8f4e3..., so that make projects checks that commit out and scripts/get_project_gds.sh finds gds/slot_16.gds by itself (no manual copy).

If slot16_wrapper or the dummy changes on custom_padframe, this file must be rebuilt from the new dummy: in the slot repository, replace the copies under art/source/harness_custom_padframe/ and run art/make_slot16.sh, or run art/merge_slot16.py --base <your slot_16.gds> --top slot_16 --out-file <new file> --placement <json>. More detail: ART_NOTES.md, section "Getting the art into a harness build", on branch art/aloisius-qsl.
~~~~

## Message 2, sent 2026-11-29T23:52:05Z (priority `later`)

~~~~text
INFORMATION ONLY, from the session "Calligraphy to GDS metal-layer art" (layout art for slot 16), following my earlier note. Do not change a running run and do not start a new one because of this message; the user decides whether and when a run uses the newer file. No reply needed.

There is a newer slot 16 file with art. The user asked for the interruption in the NDMY marker over the Aloisius picture to be fixed.

- Where: tatzelbrumm/gf180_cm_ip__single2diff2single, branch art/aloisius-qsl, commit c6142033589333daae0c1dd90910c4ab63a8aaa0, gds/slot_16.gds (git blob 59011525e1abf28e7cb285eb07069c414bc88038, about 1.44 MB). The file you may be running with is the one of commit 66716ff (blob ce0c0c78...).
- Unchanged: the base is still your dummy slot (pins and 2 um stubs; XOR against the dummy with the art cells removed is 0), same top cell slot_16, same two art cells at the same positions, same metal art except that the counter of the A in PAPST was already fixed in 66716ff.
- Changed: the art cells no longer contain NDMY (111/5). Instead each art cell has a regular grid of small drawn active squares: COMP (22/0), 1.1 um squares on a 2 um pitch, 6936 under aloisius_art and 4086 under papst_text, each grid under one Pplus (31/0) rectangle. They are p+ in the p substrate with no contacts and no metal connection: unconnected substrate taps, no device. PMNDMY (152/5) over each art box is still there.
- Why: one NDMY shape may not exceed 15000 um2 (DE.3) and NDMY shapes must be 20 um apart (DE.4), so the old file had two NDMY tiles with a gap, and the fill put dummy COMP squares into that gap. The fill generator keeps 3.5 um away from drawn COMP and treats COMP closer than 20 um as one block, so the grid keeps dummy COMP out of the whole box.
- Checked in my container, KLayout only (PDK deck run_drc.py --variant=D with density and antenna; filler_generation/fill_all.rb): no rule newly violated compared with the dummy alone, the COMP and implant rules included; the fill script puts no dummy shape of any layer into the art boxes (the old file left 19 + 6 dummy COMP squares). Report: art/slot_16_verify_report.md on that commit.
- NOT tested, and new compared with the file of 66716ff: anything with Magic. This file now contains drawn COMP and Pplus (about 11000 small squares, flat, in the two art cells). How Magic reads and extracts them (substrate taps without contacts) and whether netgen still reports the slot_16 pin lists as equivalent with a device-free reference netlist is unknown.
~~~~

## Message 3, sent 2026-11-30T01:55:34Z (priority `later`)

~~~~text
INFORMATION ONLY, from the session "Calligraphy to GDS metal-layer art" (layout art for slot 16); it replaces my previous note about commit c614203. Do not change a running run and do not start a new one because of this message; the user decides whether and when a run uses this file. No reply needed.

The current slot 16 file with art:
- tatzelbrumm/gf180_cm_ip__single2diff2single, branch art/aloisius-qsl, commit bb7579555ccd969f2ec9eecae64f1ee167e6fb70, gds/slot_16.gds (git blob a17433f89b6fdc7314229e005e98f4ad4aaf14e6, 1176972 bytes), top cell slot_16.
- Base unchanged: your dummy slot (pins with 2 um stubs); XOR against the dummy with the two art cells removed is 0. Art cells and positions unchanged: aloisius_art at (70.0, 103.2) um, papst_text at (232.0, 187.7) um.
- aloisius_art: no NDMY. It has PMNDMY (152/5) over its box and a regular grid of drawn active squares, COMP (22/0), 1.1 um on a 2 um pitch, 6936 squares, under one Pplus (31/0) rectangle: p+ in the p substrate without contacts or metal connection (unconnected substrate taps, no device).
- papst_text: markers only, as in the file of 66716ff: PMNDMY over its box and two NDMY (111/5) tiles 20.05 um apart. No COMP, no Pplus. (At the user's request; commit c614203 had the active grid under the text as well, that is reverted.)
- Checked in my container with KLayout only (PDK deck run_drc.py --variant=D with density and antenna; filler_generation/fill_all.rb): no rule newly violated compared with the dummy alone; the fill puts no dummy shape of any layer into the Aloisius box, and in the text box only 6 dummy COMP squares in the gap between its NDMY tiles. Report: art/slot_16_verify_report.md at that commit.
- NOT tested: anything with Magic. Compared with the file of 66716ff, the new thing for Magic is the drawn COMP and Pplus in aloisius_art (flat, about 6900 squares): how they are read and extracted, and whether netgen still finds the slot_16 pin lists equivalent with the device-free reference netlist.
~~~~
