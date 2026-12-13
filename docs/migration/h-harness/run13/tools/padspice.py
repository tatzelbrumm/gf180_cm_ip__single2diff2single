#!/usr/bin/env python3
"""padspice.py <run_lvs_ocd_chipalooza.sh> <pad spice> ...: (run 13, h-harness, scratch only) read the slot 16 pads'
spice into circuit2 right after the PDK's gf180mcu_ocd_io.spice, so that the reference knows the custom pad cells."""
import re, sys
p, pads = sys.argv[1], sys.argv[2:]
s = open(p).read()
m = re.search(r"^readnet spice \$\{PDK_ROOT\}/\$\{PDK\}/libs\.ref/gf180mcu_ocd_io/spice/gf180mcu_ocd_io\.spice \\\$circuit2\n", s, re.M)
assert m, "anchor"
add = "# (h-harness run 13, scratch only) the slot 16 custom pads' spice of gf180_cm_slot16 a3e981e\n" + \
      "".join(f"readnet spice {x} \\$circuit2\n" for x in pads)
open(p, "w").write(s[:m.end()] + add + s[m.end():])
