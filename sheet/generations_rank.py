from generations_report import fetch,csv,np

with open('generations_rank.csv','w',newline='') as f:
    w=csv.writer(f,lineterminator='\n')
    w.writerow('generation comparisons earlier ties later fraction'.split())
    rows=[r for r in fetch('_read') if r['ms']=='10' and r['waves']=='8']
    for g in range(6):
        arms=[]
        for k in ['collision_ms','blank_ms']:
            arms.append(np.array([sum(int(r[k]) for r in rows if int(r['seed'])==s and int(r['generation'])==g) for s in range(2801,2807)]))
        a,b=arms
        assert a.min()>0 and b.min()>0
        d=b[None,:]-a[:,None]
        for name,mask in [('matched',np.eye(6,dtype=bool)),('unmatched',~np.eye(6,dtype=bool))]:
            v=d[mask]
            w.writerow([g,name,(v>0).sum(),(v==0).sum(),(v<0).sum(),np.mean(np.sign(v)*.5+.5)])
