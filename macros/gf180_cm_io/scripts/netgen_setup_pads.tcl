# SPDX-FileCopyrightText: 2026 Christoph Maier
# SPDX-License-Identifier: Apache-2.0
# netgen setup for the gutted pads: the PDK setup, then no parallel merging of the salicide-blocked transistors.
# Why: the pad library draws the two fingers of a leg mirrored (drain in the middle), so Magic extracts one with
# D = PAD and one with D = DVDD (s_sab / d_sab swapped accordingly). The PDK setup permutes D and S of *_dss devices
# and associates d_sab / s_sab with them, which works per device; but when netgen first merges two parallel fingers
# of opposite orientation, the merged device keeps one finger's s_sab / d_sab and the comparison reports a property
# error. Both netlists here have one device per finger, so comparing finger by finger is the stricter check.
source [file join $::env(PDK_ROOT) $::env(PDK) libs.tech netgen $::env(PDK)_setup.tcl]
foreach dev {nfet_06v0_dss pfet_06v0_dss nfet_03v3_dss pfet_03v3_dss} {
    foreach c {1 2} {
        if {[catch {property "-circuit$c $dev" parallel disable} e]} {puts "netgen_setup_pads: $dev circuit$c: $e"}
    }
}
