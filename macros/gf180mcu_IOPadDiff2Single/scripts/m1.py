from concurrent.futures import ProcessPoolExecutor
import d2s_sim as S, json
cases=[3.0,3.3,5.0,5.5]
def f(v):
    r=S.dc(vdd=v); r.update(S.loop(vdd=v)); r.update(S.acl(vdd=v)); return v,r
res={}
with ProcessPoolExecutor(4) as ex:
    for v,r in ex.map(f,cases):
        res[v]={k:(float(x) if not isinstance(x,str) else x) for k,x in r.items() if k!='log'}
        print(v,'gain %.4f off %.2fmV inl %.2fmV iq %.0f idd %.0f T0 %.1f fc %.2f PM %.1f bw %.2f'%(r['gain'],r['offset_vd0']*1e3,r['inl']*1e3,r['iq_p']*1e6,r['idd']*1e6,r['T0_db'],r['fc']/1e6,r['pm'],r['bw']/1e6))
json.dump(res,open('/home/user/work/m1_tt.json','w'),indent=1)
