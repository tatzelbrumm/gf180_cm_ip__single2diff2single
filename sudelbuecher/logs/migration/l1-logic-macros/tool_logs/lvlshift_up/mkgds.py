import sys, klayout.db as db
src = db.Layout(); src.read("/foss/pdks/gf180mcuD/libs.ref/gf180mcu_ocd_io/gds/gf180mcu_ocd_io.gds")
s = src.cell("lvlshift_up")
outdir, out_net = sys.argv[1], sys.argv[2]   # out_net: "$2" or "$3" point choice
pts = {"$2": (93.720, 273.127), "$3": (94.635, 272.355)}
# 1) the delivered cell, unchanged, alone; its origin kept
a = db.Layout(); a.dbu = src.dbu; ca = a.create_cell("lvlshift_up"); ca.copy_tree(s); a.write(f"{outdir}/lvlshift_up.gds")
# 2) wrapper with pin labels on Metal1 label datatype 34/10
b = db.Layout(); b.dbu = src.dbu; cb = b.create_cell("lvlshift_up"); cb.copy_tree(s)
w = b.create_cell("lvlshift_up_glue"); w.insert(db.CellInstArray(cb.cell_index(), db.Trans()))
li = b.layer(34, 10)
labels = {"DVSS": (95.530, 269.545), "DVDD": (95.530, 276.765), "IN": (92.507, 272.322), "INB": (92.507, 273.707), "OUT": pts[out_net]}
for n, (x, y) in labels.items():
    w.shapes(li).insert(db.DText(n, db.DTrans(db.DVector(x, y))))
b.write(f"{outdir}/lvlshift_up_glue.gds")
print("written", labels)
