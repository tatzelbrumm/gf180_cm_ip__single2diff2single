# SPDX-FileCopyrightText: 2026 Christoph Maier
# SPDX-License-Identifier: Apache-2.0
"""Deterministic GDS writing for the output pad scripts (session l2-output-pad): no write date in the BGNLIB / BGNSTR
records (KLayout gds2_write_timestamps off) and, for .gz, a gzip stream with mtime 0 and no file name. A rebuild then
gives the same bytes as the committed file, not only the same geometry."""
import gzip

import klayout.db as db


def write_gds(ly, path):
    opt = db.SaveLayoutOptions()
    opt.format = "GDS2"
    opt.gds2_write_timestamps = False
    data = ly.write_bytes(opt)
    with open(path, "wb") as f:
        if path.endswith(".gz"):
            with gzip.GzipFile(filename="", mode="wb", fileobj=f, mtime=0) as g:
                g.write(data)
        else:
            f.write(data)
