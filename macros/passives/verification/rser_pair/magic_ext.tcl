
gds read /home/user/gf180_cm_ip__single2diff2single/macros/passives/layout/gds/rser_pair.gds
load rser_pair
select top cell
extract do local
extract no capacitance
extract no coupling
extract no resistance
extract all
ext2spice lvs
ext2spice -o rser_pair_ext.spice
quit -noprompt
