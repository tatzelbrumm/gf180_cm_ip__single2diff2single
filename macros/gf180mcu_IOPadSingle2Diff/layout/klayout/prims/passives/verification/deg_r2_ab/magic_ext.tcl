
gds read /home/user/gf180_cm_ip__single2diff2single/macros/gf180mcu_IOPadSingle2Diff/layout/prims/passives/layout/gds/deg_r2_ab.gds
load deg_r2_ab
select top cell
extract do local
extract no capacitance
extract no coupling
extract no resistance
extract all
ext2spice lvs
ext2spice -o deg_r2_ab_ext.spice
quit -noprompt
