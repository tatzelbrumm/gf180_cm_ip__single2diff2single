
gds read /home/user/gf180_cm_ip__single2diff2single/macros/passives/layout/gds/deg_r6_ab.gds
load deg_r6_ab
select top cell
extract do local
extract no capacitance
extract no coupling
extract no resistance
extract all
ext2spice lvs
ext2spice -o deg_r6_ab_ext.spice
quit -noprompt
