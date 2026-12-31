"""Measure incident light at the original and adaptive sampling instants."""
from reversal import *
def log(rule,w):
    s=Sheet(41,3101,.01)
    s.q[:]=np.load(out/f'3101_10_0_{rule}_15.npy')[12]
    for axis in [0,1]:
        a=Sheet(41,3101013,.01)
        a.q[:]=s.q
        a.strike(fronts[axis])
        marks=[np.full_like(s.q,np.nan) for _ in range(2)]
        for i in range(600):
            low=a.flame<.30
            early=a.flame<a.q
            _,light=a.step()
            for z,m in zip(marks,[low&(a.flame>=.30),early&(a.flame>=a.q)]):
                z[m]=light[m]
            if not a.flame.any():break
        for location,mask in [('old',v&(s.q<=.225)),('other',h),('bg',bg)]:
            for k,z in enumerate(marks):
                u=z[mask]
                if not len(u):continue
                assert np.isfinite(u).all()
                w.writerow([rule,axis,location,k,len(u),u.mean(),(u>4.5).mean(),np.maximum(0,u-4.5).mean(),np.maximum(0,4.5-u).mean()])
if __name__=='__main__':
    with open('reversal_diag.csv','w',newline='') as f:
        w=csv.writer(f,lineterminator='\n')
        w.writerow('rule axis location early n mean above excess deficit'.split())
        for rule in rules:log(rule,w)
