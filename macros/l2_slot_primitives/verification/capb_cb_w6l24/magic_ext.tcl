
gds read /home/user/gf180_cm_ip__single2diff2single/macros/l2_slot_primitives/layout/gds/capb_cb_w6l24.gds
load capb_cb_w6l24
select top cell
extract do local
extract no capacitance
extract no coupling
extract no resistance
extract all
ext2spice lvs
ext2spice -o capb_cb_w6l24_ext.spice
quit -noprompt
