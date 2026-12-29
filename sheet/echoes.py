"""Event accounting, including failed ignitions. No feedback from observations."""
from play_q import X,Y,mid,Sheet,np,learn,trials,batch,Path,csv
out=Path('results/overnight')
out.mkdir(exist_ok=True)
pair=(X==40)&(abs(Y-40)==22)


def training(seed,dt):
    return learn(Sheet(seed=seed,dt=dt),pair)


def study(job):
    seed,dt=job
    q=training(seed,dt)
    np.save(out/f'q{seed}.npy',q)
    rows=[]
    for gap in (4.8,5.6):
        s=Sheet(seed=seed+30000,dt=dt)
        s.q[:]=q
        hits=np.zeros_like(X,dtype=np.int16)
        peak=np.zeros((6,*X.shape))
        when=np.full_like(peak,np.nan)
        frames=[]
        for i in range(round(19/dt)):
            if i==0 or i==round(gap/dt):
                hit=s.strike(mid)
                hits[hit]+=1
                when[hits[hit],Y[hit],X[hit]]=i*dt
            fired,_=s.step()
            hits[fired]+=1
            when[hits[fired],Y[fired],X[fired]]=(i+1)*dt
            peak[hits,Y,X]=np.maximum(peak[hits,Y,X],s.flame)
            if seed==11 and (i+1)%round(.1/dt)==0:
                frames.append([s.flame.copy(),hits.copy(),(peak>q-.02).sum(0)])
            if (i+1)*dt>gap and not s.flame.any():
                break
        assert not s.flame.any()
        glow=(peak>q-.02).sum(0)
        bright=(peak>=q).sum(0)
        triple=hits>=3
        np.savez(out/f'echo{seed}_{gap}.npz',frames=np.array(frames,dtype='float32'),peak=peak,when=when,q=q)
        if triple.any():
            y,x=np.argwhere(triple)[0]
            print(seed,gap,'example',x,y,q[y,x],when[1:4,y,x],peak[1:4,y,x],flush=True)
        rows.append([seed,dt,gap,triple.sum(),(glow>=3).sum(),(bright>=3).sum(),(glow>=2).sum(),
                     ((peak[2]<=q-.02)&triple).sum(),((peak[3]>q-.02)&triple).sum()])
    return rows


if __name__=='__main__':
    batch(study,trials,'echoes.csv','seed dt gap hit3 glow3 bright3 glow2 second_dark_of_three third_glows_of_three')
