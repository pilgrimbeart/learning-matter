from selective_reads import *

def rows(name):
    with open(name+'.csv') as f:return list(csv.DictReader(f))

def lookup(records,t,r,k,d,n):
    return [a for a in records if (int(a['seed']),int(a['ms']),int(a['first']))==t and a['rule']==r and a['kind']==k and int(a['delay'])==d and int(a['n'])==n]

def report():
    probes=rows('selective_reads')
    results=rows('selective_confirm')+rows('selective_controls')
    with open('selective_summary.csv','w',newline='') as f:
        w=csv.writer(f,lineterminator='\n')
        w.writerow('seed ms first rule kind delay n old new retained mean_old_lead_ms min_lead max_lead'.split())
        for t in fresh:
            for r in (rules if t in controls else ['gentle']):
                plans=[('pair',0,12),('alternating',0,12)]
                if r=='gentle':plans+=main[1:]
                for k,d,n in plans:
                    a,=lookup(results,t,r,k,d,n)
                    m=load(t,r,k,d)
                    assert np.array_equal(m[0],load(t,r,'pair')[0])
                    assert np.allclose(stats(m[n],t[2])[:2],[float(a['old']),float(a['new'])])
                    reads=lookup(probes,t,r,k,d,n)
                    lag=[int(b['lead']) for b in reads]
                    assert len(lag)==3 and lag[0]==int(a['old_lead_ms'])
                    w.writerow([*t,r,k,d,n,a['old'],a['new'],a['retained'],np.mean(lag),min(lag),max(lag)])
    for ms in [10,5]:
        for rule in rules:
            sub=[r for r in rows('selective_summary') if int(r['ms'])==ms and r['rule']==rule]
            for k,d,n in [('pair',0,12),('alternating',0,12),*main[1:]]:
                group=[r for r in sub if r['kind']==k and int(r['delay'])==d and int(r['n'])==n]
                if not group:continue
                means=[np.mean([float(r[a]) for r in group]) for a in ['old','new','retained','mean_old_lead_ms']]
                print(ms,rule,k,d,n,np.round(means,5),'range',min(int(r['min_lead']) for r in group),max(int(r['max_lead']) for r in group))
    for k in ['old','new']:
        a=[r for r in rows('evidence') if r['region']==k and r['delay']=='0']
        print(k,[sum(int(r[key]) for r in a) for key in ['n','identical_until_sample','over_point1']])
    for m in ['blank_start','exchange']:
        for k in ['pair','alternating']:
            print(m,k,[int(r['lead']) for r in rows('selective_cuts') if r['mode']==m and r['kind']==k])
    for along in [True,False]:
        for n in [1,4,12]:
            sub=[r for r in rows('selective_live') if (r['first']==r['axis'])==along and int(r['n'])==n]
            assert len(sub)==6
            print('along' if along else 'across',n,[int(r['old_lead_ms']) for r in sub],np.round([float(r['retention']) for r in sub],2))
if __name__=='__main__':report()
