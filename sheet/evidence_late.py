from evidence import *
def measure(t,w):
    seed,ms,first=t
    q=maps(*t,'adaptive')[12]
    a=left.T if first==0 else left
    b=fronts[1-first]&~a
    near=(Y if first==0 else X)<=20
    old=v if not first else h
    def times(mask):
        s=Sheet(41,seed*1000+13,ms/1000)
        s.q[:]=q
        s.strike(mask)
        result=np.zeros((3,)+q.shape)
        for i in range(6000//ms):
            f=s.flame.copy()
            _,L=s.step()
            for k,m in enumerate([(f<.3)&(s.flame>=.3),(f>=.3)&(s.flame<.3),(f>0)&(s.flame==0)]):
                result[k,m]=L[m]
            if not s.flame.any():break
        return result
    paired=times(a|b)
    singles=np.where(near,times(a),times(b))
    for k,stage in enumerate(['up','down','out']):
        for name,m in [('old',old),('strong',old&(q<=.28))]:
            d=(paired[k]-singles[k])[m]
            w.writerow([*t,stage,name,m.sum(),(d>.1).sum(),(d<-.1).sum(),np.mean(abs(d)),np.max(abs(d))])
if __name__=='__main__':
    with open('evidence_late.csv','w',newline='') as f:
        w=csv.writer(f,lineterminator='\n')
        w.writerow('seed ms first stage region n higher lower mean_abs max_abs'.split())
        for t in tests:measure(t,w)
