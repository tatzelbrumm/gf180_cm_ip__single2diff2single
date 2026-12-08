
gds read /home/user/gf180_cm_ip__single2diff2single/macros/passives/verification/capb_vcm/negative/capb_vcm_neg.gds
load capb_vcm
select top cell
extract do local
extract no capacitance
extract no coupling
extract no resistance
extract all
ext2spice lvs
ext2spice -o capb_vcm_ext.spice
quit -noprompt
