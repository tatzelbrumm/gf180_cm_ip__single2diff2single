
gds read /home/user/gf180_cm_ip__single2diff2single/macros/passives/verification/rvcm/negative/rvcm_neg.gds
load rvcm
select top cell
extract do local
extract no capacitance
extract no coupling
extract no resistance
extract all
ext2spice lvs
ext2spice -o rvcm_ext.spice
quit -noprompt
