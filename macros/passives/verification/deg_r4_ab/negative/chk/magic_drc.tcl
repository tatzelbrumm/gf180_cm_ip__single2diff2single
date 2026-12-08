
gds read /home/user/gf180_cm_ip__single2diff2single/macros/passives/verification/deg_r4_ab/negative/deg_r4_ab_neg.gds
load deg_r4_ab
select top cell
drc euclidean on
catch {drc style drc(full)}
puts "DRC_STYLE [drc listall style]"
drc check
drc catchup
set n [drc list count total]
puts "DRC_TOTAL $n"
set w [drc listall why]
foreach {why boxes} $w { puts "DRC_WHY [llength $boxes] :: $why" }
quit -noprompt
