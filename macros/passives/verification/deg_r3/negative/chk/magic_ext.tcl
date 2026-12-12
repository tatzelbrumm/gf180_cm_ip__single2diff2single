
gds read /home/user/gf180_cm_ip__single2diff2single/macros/passives/verification/deg_r3/negative/deg_r3_neg.gds
load deg_r3
select top cell
extract do local
extract no capacitance
extract no coupling
extract no resistance
extract all
ext2spice lvs
ext2spice -o deg_r3_ext.spice
quit -noprompt
