
gds read /home/user/gf180_cm_ip__single2diff2single/macros/passives/layout/gds/deg_r6_slim.gds
load deg_r6_slim
select top cell
extract do local
extract no capacitance
extract no coupling
extract no resistance
extract all
ext2spice lvs
ext2spice -o deg_r6_slim_ext.spice
quit -noprompt
