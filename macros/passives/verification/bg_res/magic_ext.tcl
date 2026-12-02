
gds read /home/user/gf180_cm_ip__single2diff2single/macros/passives/layout/gds/bg_res.gds
load bg_res
select top cell
extract do local
extract no capacitance
extract no coupling
extract no resistance
extract all
ext2spice lvs
ext2spice -o bg_res_ext.spice
quit -noprompt
