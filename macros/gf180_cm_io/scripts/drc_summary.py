# SPDX-FileCopyrightText: 2026 Christoph Maier
# SPDX-License-Identifier: Apache-2.0
"""Violation count per rule in a KLayout DRC report (.lyrdb). usage: python3 -I drc_summary.py <report.lyrdb> ..."""
import sys
import xml.etree.ElementTree as ET
for f in sys.argv[1:]:
    root = ET.parse(f).getroot()
    cnt = {}
    for it in root.iter("item"):
        c = it.findtext("category").strip("'")
        cnt[c] = cnt.get(c, 0) + 1
    print(f"{f}: {sum(cnt.values())} violations; " + (", ".join(f"{k} {v}" for k, v in sorted(cnt.items())) or "clean"))
