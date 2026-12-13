
gds read /home/user/gf180_cm_ip__single2diff2single/macros/passives/verification/deg_r6/negative/deg_r6_neg.gds
load deg_r6
select top cell
extract do local
extract no capacitance
extract no coupling
extract no resistance
extract all
ext2spice lvs
ext2spice -o deg_r6_ext.spice
quit -noprompt
