
gds read /home/user/gf180_cm_ip__single2diff2single/macros/passives/verification/bg_res/negative/bg_res_neg.gds
load bg_res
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
