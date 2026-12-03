"""The slot frame of slot_16 (session l2-slot): the GDS of tatzelbrumm/gf180_cm_slot16 @ 0033b25, final/gds/slot_16.gds
(1274.27 x 412.71 um, the harness wrapper's 63 pins; its art cells are not used). Read by the phase 3 flow, p3slot.py
and p3slotroute.py. Set SLOT16_GDS to the file in a checkout of that commit; the default is this container's clone.
"""
import os

FRAME_REPO, FRAME_COMMIT = "tatzelbrumm/gf180_cm_slot16", "0033b25"
SLOT16 = os.environ.get("SLOT16_GDS", "/home/user/ext/gf180_cm_slot16/final/gds/slot_16.gds")
