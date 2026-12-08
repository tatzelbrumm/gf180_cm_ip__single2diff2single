
gds read /home/user/gf180_cm_ip__single2diff2single/macros/passives/verification/pnp8/negative/pnp8_neg.gds
load pnp8
select top cell
extract do local
extract no capacitance
extract no coupling
extract no resistance
extract all
ext2spice lvs
ext2spice -o pnp8_ext.spice
quit -noprompt
