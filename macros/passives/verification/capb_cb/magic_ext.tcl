
gds read /home/user/gf180_cm_ip__single2diff2single/macros/passives/layout/gds/capb_cb.gds
load capb_cb
select top cell
extract do local
extract no capacitance
extract no coupling
extract no resistance
extract all
ext2spice lvs
ext2spice -o capb_cb_ext.spice
quit -noprompt
