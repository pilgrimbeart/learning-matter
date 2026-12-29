from chain import X,Y,learn,Sheet,np,out,batch,trials,advance
from echoes import mid
positions=[(40,40),(15,40),(65,40),(40,15),(40,65)]


def run(job):
    seed,dt,gap=job
    rows=[]
    for condition in ('blank','learned'):
        q=np.load(out/f'q{seed}.npy') if condition=='learned' else np.full(X.shape,.30)
        s=Sheet(seed=seed+50000,dt=dt)
        s.q[:]=q
        hit=np.zeros_like(mid)
        count=np.zeros_like(X)
        fires=np.zeros_like(X)
        pulses=[[] for _ in positions]
        frames=[]
        last=7*gap
        for i in range(round((last+(82 if gap==5.6 else 18))/dt)):
            if i%round(gap/dt)==0 and i<=round(last/dt):
                fires+=s.strike(mid)
            fires+=advance(s)
            new=s.flame>s.q-.02
            rise=new&~hit
            count+=rise
            hit=new
            for k,(x,y) in enumerate(positions):
                if rise[y,x]:
                    pulses[k].append(round((i+1)*dt,4))
            if (seed==11 or gap==5.6) and (i+1)%round(.2/dt)==0:
                frames.append((np.minimum(1,2*s.flame)*255).astype('uint8'))
            if i>=round(last/dt) and not s.flame.any():
                break
        if seed==11 or gap==5.6:
            np.savez(out/f'beat{seed}_{gap}_{condition}.npz',frames=frames,count=count,final=s.q,initial=q)
        rows.append([seed,dt,gap,condition,(i+1)*dt-last,fires[40,40],count[40,40],
                     *[len(p) for p in pulses[1:]],count.min(),count.max(),(q-s.q).sum(),
                     *[' '.join(map(str,p)) for p in pulses]])
        print(seed,gap,condition,rows[-1][4:13],flush=True)
    return rows


if __name__=='__main__':
    batch(run,[(s,d,g) for s,d in trials for g in (3.2,4.8,5.6,6.4)],'rhythm.csv',
          'seed dt gap condition tail hits source west east north south min max written t0 tw te tn ts')
