crashbackups stop
drc off
gds read /home/user/gf180_cm_ip__single2diff2single/macros/gf180mcu_IOPadDiff2Single/verification/pex/gf180mcu_IOPadDiff2Single.pextmp.gds
load gf180mcu_IOPadDiff2Single
select top cell
flatten gf180mcu_IOPadDiff2Single_flat
load gf180mcu_IOPadDiff2Single_flat
cellname delete gf180mcu_IOPadDiff2Single
cellname rename gf180mcu_IOPadDiff2Single_flat gf180mcu_IOPadDiff2Single
select top cell
extract path .
extract do capacitance
extract no resistance
extract unique notopports
extract all
ext2spice lvs
ext2spice cthresh 0.01
ext2spice -o gf180mcu_IOPadDiff2Single.pex.spice
quit -noprompt
