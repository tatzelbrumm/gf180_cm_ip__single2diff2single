
gds read /home/user/gf180_cm_ip__single2diff2single/macros/passives/verification/deg_r2/negative/deg_r2_neg.gds
load deg_r2
select top cell
extract do local
extract no capacitance
extract no coupling
extract no resistance
extract all
ext2spice lvs
ext2spice -o deg_r2_ext.spice
quit -noprompt
