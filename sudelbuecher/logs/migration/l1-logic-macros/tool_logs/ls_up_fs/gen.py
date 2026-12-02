"""Parametric ls_up_fs netlist for the design sweep (scratch)."""
def net(n=10, lw=0.5, ll=20, cxw=4, cxl=4, i1p=(2, 1), i1n=(1, 1), pf=(0.5, 5), n1=(1, 1), name="ls_up_fs"):
    L = [f".subckt {name} vddh vss in out out_b", f"XN1 x in vss vss nfet_06v0 W={n1[0]}u L={n1[1]}u nf=1"]
    nodes = ["x"] + [f"l{i}" for i in range(1, n)] + ["vddh"]
    for i in range(n):
        L.append(f"XPL{i+1} {nodes[i]} vss {nodes[i+1]} vddh pfet_06v0 W={lw}u L={ll}u nf=1")
    L.append(f"XPF x y vddh vddh pfet_06v0 W={pf[0]}u L={pf[1]}u nf=1")
    if cxw:
        L.append(f"XCX vddh x vddh vddh pfet_06v0 W={cxw}u L={cxl}u nf=1")
    L += [f"XI1P y x vddh vddh pfet_06v0 W={i1p[0]}u L={i1p[1]}u nf=1", f"XI1N y x vss vss nfet_06v0 W={i1n[0]}u L={i1n[1]}u nf=1",
          "XI2P out_b y vddh vddh pfet_06v0 W=2u L=1u nf=1", "XI2N out_b y vss vss nfet_06v0 W=1u L=1u nf=1",
          "XI3P out out_b vddh vddh pfet_06v0 W=2u L=1u nf=1", "XI3N out out_b vss vss nfet_06v0 W=1u L=1u nf=1", f".ends {name}"]
    return "\n".join(L) + "\n"


def net_dual(n=10, lw=0.5, ll=20, cxw=4, cxl=4, i1p=(1, 2), i1n=(1, 1), pf=(0.5, 5), n1=(1, 1), n2=(2, 1), name="ls_up_fs"):
    """in / in_b version: XN2 (gate in_b) pulls y low on disable."""
    s = net(n, lw, ll, cxw, cxl, i1p, i1n, pf, n1, name)
    s = s.replace(f".subckt {name} vddh vss in out out_b", f".subckt {name} vddh vss in in_b out out_b")
    return s.replace(f".ends {name}", f"XN2 y in_b vss vss nfet_06v0 W={n2[0]}u L={n2[1]}u nf=1\n.ends {name}")
