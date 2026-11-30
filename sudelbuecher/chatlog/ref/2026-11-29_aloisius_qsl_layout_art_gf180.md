<!--
SPDX-FileCopyrightText: 2026 Christoph Maier
SPDX-License-Identifier: Apache-2.0
-->
# External sources used by the 2026-11-29 Aloisius layout-art session (indexed, not copied)

- [tatzelbrumm/gf180mcu_ocd_chipalooza](https://github.com/tatzelbrumm/gf180mcu_ocd_chipalooza), `main` at `9dcda7e` (read only): `gds/slot16_wrapper.gds`, `config.txt` (slot 16).
- wafer.space gf180mcu PDK, variant `gf180mcuD` (sparse git checkout in the container; ciel's host is blocked there): `libs.tech/klayout/tech/drc/` (`run_drc.py`, `rule_decks/layers_def.drc`
  and the metal, MetalTop, dummy-exclude and slot decks), `filler_generation/fill_all.rb`.
- [efabless/globalfoundries-pdk-libs-gf180mcu_fd_pr](https://github.com/efabless/globalfoundries-pdk-libs-gf180mcu_fd_pr) and [google/gf180mcu-pdk](https://github.com/google/gf180mcu-pdk): looked at
  first for the KLayout deck; they know variants A to C only, so the wafer.space deck was used.
- `tatzelbrumm/sg13cmos5l_cm_ip__single2diff2single`, branch `art/tughra-metal`: `art/skill/layout-art-from-image/` (the method this work started from) and its notes branch
  `art/tughra-metal-sudelbuecher` (chat log conventions, export tool).
- The user's files: `QSL.svg` (the QSL card) and `aloisius_with_wings_luhja.jpg` (Aloisius with wings), both committed under `art/source/` of the design branch.
- Arms of Benedict XVI (the bear of St Corbinian with the pack; blazon quoted in the chat from memory, not from a fetched page).
- Ludwig Thoma, "Ein Münchner im Himmel" (1911): the story behind the figure. Read: search-result summaries of
  [muenchen.de](https://www.muenchen.de/leben/typisch-muenchen/muenchner-originale/muenchner-im-himmel.html), [muenchenwiki.de](https://www.muenchenwiki.de/wiki/Engel_Aloisius) and
  [freewalkingtour.com](https://freewalkingtour.com/de/blog/engel-aloisius-maskottchen-muenchen/) (the pages themselves are blocked from the container).
- <https://duerager.at/images/Ein_Muenchner_im_Himmel.pdf> (linked by the user): not reachable on 2026-11-29; the host was allowed on 2026-11-30 and the PDF read then (6 pages, the story after Thoma with
  stills of the Reiner film). Compared with the redrawn figure; nothing in the design was changed because of it. Not copied.
- Linked or named by the user, **not read**: <https://www.hofbraeuhaus-shop.de/Glaeser-Kruege/> (host allowed, the site answers 403 to automated requests), the ARD Mediathek video
  (the host `www.ardmediathek.de` is reachable since 2026-11-30; a video cannot be watched from the session), pictures of Aloisius figurines and key fobs on eBay (left out at the user's wish). Nothing in the design comes from them.
- Wikimedia Commons, searched on 2026-11-30 (no figurines there); two pictures viewed as 960 px / 500 px thumbnails, compared with the redrawn figure, nothing changed, not copied:
  [Hofbräuhaus München Aloisius (53324047512).jpg](https://commons.wikimedia.org/wiki/File:Hofbr%C3%A4uhaus_M%C3%BCnchen_Aloisius_(53324047512).jpg) (the figure hanging in the Hofbräuhaus) and
  [Engel Aloisius, Detail Elisabethmark Muenchen Graffiti.jpg](https://commons.wikimedia.org/wiki/File:Engel_Aloisius,_Detail_Elisabethmark_Muenchen_Graffiti.jpg). Their licences were not read.
- Hergé's ligne claire and Uderzo, named by the user as the model for the redrawing: no source was read.
