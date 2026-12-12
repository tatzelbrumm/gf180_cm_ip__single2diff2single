#!/usr/bin/env python3
"""gds_same_but_dates.py <a.gds[.gz]> <b.gds[.gz]>: are two GDS files identical record by record, except for the
date fields of BGNLIB and BGNSTR (write / modification times)? Prints SAME_BUT_DATES or the first differing record
(session h-harness)."""
import gzip, struct, sys


def records(p):
    b = (gzip.open if p.endswith(".gz") else open)(p, "rb").read()
    i = 0
    while i < len(b):
        n, t = struct.unpack(">HH", b[i:i + 4])
        if n == 0:
            break
        yield t, b[i + 4:i + n]
        i += n


ra, rb = list(records(sys.argv[1])), list(records(sys.argv[2]))
dates = 0
for k, ((ta, da), (tb, db)) in enumerate(zip(ra, rb)):
    if ta != tb:
        sys.exit(f"DIFFERENT record {k}: type {ta:04x} vs {tb:04x}")
    if da != db:
        if ta in (0x0102, 0x0502):          # BGNLIB, BGNSTR: 12 int16 date fields
            dates += 1
            continue
        sys.exit(f"DIFFERENT record {k}: type {ta:04x}")
if len(ra) != len(rb):
    sys.exit(f"DIFFERENT record count {len(ra)} vs {len(rb)}")
print(f"SAME_BUT_DATES records {len(ra)}, date records differing {dates}")
