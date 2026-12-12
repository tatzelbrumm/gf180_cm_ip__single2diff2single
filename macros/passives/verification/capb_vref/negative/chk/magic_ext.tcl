
gds read /home/user/gf180_cm_ip__single2diff2single/macros/passives/verification/capb_vref/negative/capb_vref_neg.gds
load capb_vref
select top cell
extract do local
extract no capacitance
extract no coupling
extract no resistance
extract all
ext2spice lvs
ext2spice -o capb_vref_ext.spice
quit -noprompt
