import sys, importlib.util
spec=importlib.util.spec_from_file_location("ioc", sys.argv[1]); ioc=importlib.util.module_from_spec(spec); spec.loader.exec_module(ioc)
import klayout.db as kdb
UM=1000
for gds in sys.argv[2:]:
    ly=kdb.Layout(); ly.read(gds); top=ly.top_cell()
    R={k: ioc.reg(ly, top, v) for k, v in ioc.L.items()}
    nw,dnw=R["nwell"],R["dnwell"]; diff=R["comp"]-R["poly"]; nd,pd=diff&R["nplus"],diff&R["pplus"]
    psub_tap=pd-nw-dnw; nw_tap=nd&nw
    print("==", top.name)
    for name,tap in (("Nwell guard (N+ in NW) rings", nw_tap),("Psub (P+) rings", psub_tap)):
        for ring,hole in ioc.rings(tap):
            ob,hb=ring.bbox(),hole.bbox()
            if hb.width()<5000 or hb.height()<5000: continue  # skip per-stripe holes
            sides=[(hb.left-ob.left)/UM,(ob.right-hb.right)/UM,(hb.bottom-ob.bottom)/UM,(ob.top-hb.top)/UM]
            nar=ring.width_check(2000)
            locs=sorted({(round(e.first.p1.x/UM,1),round(e.first.p1.y/UM,1)) for e in nar.each()})[:6]
            print(f"  {name}: outer {ob} hole {hb}; bbox side widths L R B T {sides}; <2um spots {nar.count()} e.g. {locs}; "
                  f"lumk inside {(R['lumk'] & hole).area()/UM**2:.0f} um2")
