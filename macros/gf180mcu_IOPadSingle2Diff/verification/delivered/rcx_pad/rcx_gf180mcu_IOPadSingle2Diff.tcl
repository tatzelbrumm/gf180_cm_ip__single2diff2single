crashbackups stop
drc off
gds read gf180mcu_IOPadSingle2Diff.rcxtmp.gds
load gf180mcu_IOPadSingle2Diff
select top cell
expand
flatten gf180mcu_IOPadSingle2Diff_flat
load gf180mcu_IOPadSingle2Diff_flat
select top cell
cellname delete gf180mcu_IOPadSingle2Diff
cellname rename gf180mcu_IOPadSingle2Diff_flat gf180mcu_IOPadSingle2Diff
select top cell
extract path .
extract unique notopports
extract all
ext2sim labels on
ext2sim
extresist tolerance 10
extresist
ext2spice lvs
ext2spice cthresh 0.01
ext2spice extresist on
ext2spice -o gf180mcu_IOPadSingle2Diff.rcx.spc
quit -noprompt
