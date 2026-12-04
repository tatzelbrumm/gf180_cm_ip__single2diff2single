crashbackups stop
drc off
gds read s2d_slot.rcxtmp.gds
load s2d_slot
select top cell
expand
flatten s2d_slot_flat
load s2d_slot_flat
select top cell
cellname delete s2d_slot
cellname rename s2d_slot_flat s2d_slot
select top cell
extract path .
extract unique notopports
extract all
ext2sim labels on
ext2sim
extresist tolerance 10
extresist
ext2spice lvs
ext2spice cthresh 0.01
ext2spice extresist on
ext2spice -o s2d_slot.rcx.spc
quit -noprompt
