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
- Asked for by the user but **not readable** from the container: <https://www.hofbraeuhaus-shop.de/Glaeser-Kruege/> (the site answers 403), <https://duerager.at/images/Ein_Muenchner_im_Himmel.pdf>,
  the ARD Mediathek video, pictures of Aloisius figurines and key fobs (eBay, Wikimedia). Nothing in the design comes from them.
- Hergé's ligne claire and Uderzo, named by the user as the model for the redrawing: no source was read.
