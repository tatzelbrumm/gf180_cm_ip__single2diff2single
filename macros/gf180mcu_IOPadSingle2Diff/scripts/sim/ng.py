import subprocess, re, os, tempfile
TMP=os.environ.get('S2D_TMP', os.path.join(os.path.dirname(os.path.abspath(__file__)),'run'))
os.makedirs(TMP, exist_ok=True)
M='/foss/pdks/gf180mcuD/libs.tech/ngspice'
RESC={'typical':'res_typical','ss':'res_ss','ff':'res_ff','sf':'res_typical','fs':'res_typical'}
def models(corner='typical', res=None, cap=None):
    res = res or RESC[corner]
    cap = cap or {'typical':'moscap_typical','ss':'moscap_ss','ff':'moscap_ff'}.get(corner,'moscap_typical')
    dio = {'typical':'diode_typical','ss':'diode_ss','ff':'diode_ff'}.get(corner,'diode_typical')
    return f""".include {M}/design.ngspice
.lib {M}/sm141064.ngspice {corner}
.lib {M}/sm141064.ngspice {res}
.lib {M}/sm141064.ngspice {cap}
.lib {M}/sm141064.ngspice {dio}
"""
def run(body, control, corner='typical', temp=27, res=None, keep=None, timeout=600, extra='', seed=None):
    deck = f"* auto\n{models(corner,res)}{extra}\n.temp {temp}\n.option savecurrents=0\n{body}\n.control\nset noaskquit\n{control}\n.endc\n.end\n"
    d = tempfile.mkdtemp(dir=TMP) if keep is None else keep
    os.makedirs(d, exist_ok=True)
    f = os.path.join(d,'deck.spice'); open(f,'w').write(deck)
    import shutil; shutil.copy('/foss/pdks/gf180mcuD/libs.tech/ngspice/.spiceinit', d)
    if seed is not None: open(os.path.join(d,'.spiceinit'),'a').write(f'\nset rndseed={seed}\n')
    p = subprocess.run(['ngspice','-b',f],capture_output=True,text=True,cwd=d,timeout=timeout)
    out = p.stdout + p.stderr
    vals = {}
    for m in re.finditer(r'^RES\s+(\S+)\s*=\s*(\S+)', out, re.M):
        try: vals[m.group(1)] = float(m.group(2))
        except: vals[m.group(1)] = m.group(2)
    return vals, out
