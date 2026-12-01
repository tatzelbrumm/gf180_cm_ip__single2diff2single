
gds read /home/user/gf180_cm_ip__single2diff2single/macros/passives/layout/gds/capl_pair.gds
load capl_pair
select top cell
extract do local
extract no capacitance
extract no coupling
extract no resistance
extract all
ext2spice lvs
ext2spice -o capl_pair_ext.spice
quit -noprompt
