from reversal_confirm import *
def rows(name):
    with open('reversal_'+name+'.csv') as f:return list(csv.DictReader(f))

def report():
    results=rows('read')
    assert len(results)==sum(11 if r=='adaptive' else 5 for r in methods)*len(tests)
    with open('reversal_summary.csv','w',newline='') as f:
        w=csv.writer(f,lineterminator='\n')
        w.writerow('ms rule seed first switch1 switch2 old_after_one initial12 other24 initial36 floor36 background36 lead12 lead13 lead24 lead25 lead36'.split())
        for s,ms,a in tests:
            for rule in methods:
                q=maps(s,ms,a,rule)
                assert q.shape==(37,41,41) and np.all((q>=.22)&(q<=.3))
                if rule=='original':assert (np.diff(q,axis=0)<=0).all()
                d=np.array([stats(u,a) for u in q])
                def cross(i,j):
                    return next((k for k in range(1,13) if d[i+k,j]>d[i+k,1-j]),0)
                lag=[]
                for i in [12,13,24,25,36]:
                    rr=[int(r['latest_advantage_ms']) for r in results if (int(r['seed']),int(r['ms']),r['rule'],int(r['lesson']))==(s,ms,rule,i)]
                    assert len(rr)==(3 if rule=='adaptive' and i%12==0 else 1)
                    lag.append(np.mean(rr))
                w.writerow([ms,rule,s,a,cross(12,1),cross(24,0),d[13,0]/d[12,0],d[12,0],d[24,1],d[36,0],d[36,3],d[36,2],*lag])
    rr=rows('summary')
    for ms in [10,5]:
        for rule in methods:
            a=[r for r in rr if r['rule']==rule and int(r['ms'])==ms]
            values=lambda k:np.array([float(r[k]) for r in a])
            print(ms,rule,'cross',values('switch1'),values('switch2'),'retained',values('old_after_one').round(2),
                  'floor',values('floor36'),'leads',np.array([values('lead'+str(i)) for i in (12,13,24,25,36)]).mean(axis=1).round(1),'24',values('lead24'))
if __name__=='__main__':report()
