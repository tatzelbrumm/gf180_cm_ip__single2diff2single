drc off
crashbackups stop
units microns
snap internal
load gf180mcu_ocd_io__fill10 -silent
select top cell
expand
flatten gf180_cm_io__fill10_rails
load gf180_cm_io__fill10_rails
select top cell
box values -1 -1 11 351
erase *,-m3,-via3,-m4,-via4,-m5
foreach t {mvnmoscap mvpmoscap m1 m2 via1 via2 mvnmos mvpmos} {catch {erase $t}}
erase labels
puts "TYPES [what -list]"
property FIXED_BBOX "0 0 10 350"
save gf180_cm_io__fill10_rails
load gf180mcu_ocd_io__fill5 -silent
select top cell
expand
flatten gf180_cm_io__fill5_rails
load gf180_cm_io__fill5_rails
box values -1 -1 6 351
erase *,-m3,-via3,-m4,-via4,-m5
foreach t {mvnmoscap mvpmoscap m1 m2 via1 via2 mvnmos mvpmos} {catch {erase $t}}
erase labels
property FIXED_BBOX "0 0 5 350"
save gf180_cm_io__fill5_rails
quit -noprompt
