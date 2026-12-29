"""Four passive recording points. Each pair independently ordered and trained."""
from balance import sets,np,hub,perform,read,out,csv

sites=[(45,10),(45,50),(50,15),(50,45)]
fresh=(1301,1319,1327)


def sample(a):
    return [a[y,x] for x,y in sites]


if __name__=='__main__':
    with open('local_balance.csv','w',newline='') as f:
        w=csv.writer(f,lineterminator='\n')
        w.writerow('pair group seed block word first second third'.split())
        for s in fresh:
            rng=np.random.default_rng(s)
            times=np.rint((np.array([.6,1.2,1.8])+rng.uniform(-.06,.06,(3,3)))*200)/200
            for name,group,seed in zip('XY',sets,[s,s+500]):
                order=np.random.default_rng(seed+700)
                q=None
                for block,beats in enumerate(times):
                    for j,word in enumerate(order.permutation(group)):
                        q,hits,_,_,_,on=perform(hub,word[1:],.6,seed+1000*(block*3+j),q=q,when=beats)
                        assert not on and hits==word[1:]
                        w.writerow([s,name,seed,block,word[1:],*beats])
                a,frames=read(q,'A',seed,.005,s==fresh[0])
                np.save(out/f'fresh_{s}_{name}_A.npy',a)
                if frames.size:
                    np.save(out/f'fresh_{s}_{name}_A_film.npy',frames)
                print(s,name,sample(a),flush=True)
                f.flush()
