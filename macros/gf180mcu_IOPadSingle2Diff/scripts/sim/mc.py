import sys, numpy as np
from multiprocessing import Pool
from dc import dc
def job(s):
    r=dc(VDD,VCM,VREF,'typical',27,span=0.5,step=0.05,seed=s)
    return r['vos_mV'], r['gain'], r['cmerr_mV']
if __name__=='__main__':
    N=int(sys.argv[1]); VDD=float(sys.argv[2]) if len(sys.argv)>2 else 3.3
    VCM=1.2; VREF=1.0
    with Pool(4) as p: R=np.array(p.map(job, range(1,N+1)))
    for i,n in enumerate(['vos_mV','gain','cmerr_mV']):
        print(f"{n}: mean {R[:,i].mean():.4f} sigma {R[:,i].std(ddof=1):.4f} min {R[:,i].min():.4f} max {R[:,i].max():.4f}")
