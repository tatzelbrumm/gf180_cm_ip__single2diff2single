# SPDX-FileCopyrightText: 2026 Christoph Maier
# SPDX-License-Identifier: Apache-2.0
# Library paths of the glue library, sourced by every macros/glue/<cell>/schematic/xschem/xschemrc and
# testbenches/xschem/xschemrc after the template part: the Avalon 3.3 V standard cell symbols (used inside the
# harness's analog switches) and the schematic folder of every glue macro (cells that instantiate other glue cells).
append_xschem_library_path_unique $env(PDK_ROOT)/$env(PDK)/libs.ref/gf180mcu_as_sc_mcu7t3v3/xschem
foreach d [lsort [glob -nocomplain -type d [file join [file dirname [info script]] * schematic xschem]]] {
  append_xschem_library_path_unique $d
}
