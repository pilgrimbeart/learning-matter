from play_q import X,Y,mid,Sheet,np,out,trials,batch,learn


def run(job):
    seed,dt,trained=job
    q=learn(Sheet(seed=seed,dt=dt),(X==40)&(abs(Y-40)==22)) if trained else np.full(X.shape,.30)
    rows=[]
    for gap in (0,4.8,5.6,7.5):
        s=Sheet(seed=seed+30000,dt=dt)
        s.q[:]=q
        hits=s.strike(mid).astype(int)
        frames=[]
        for i in range(round(19/dt)):
            if gap and i==round(gap/dt):
                hits+=s.strike(mid)
            fired,_=s.step()
            hits+=fired
            if seed==11 and (i+1)%round(.1/dt)==0:
                frames.append(s.flame.astype('float32'))
            if (i+1)*dt>gap and not s.flame.any():
                break
        if seed==11:
            np.save(out/f'again{trained}_{gap}.npy',frames)
        remote=np.hypot(X-40,Y-40)>=15
        rows.append([seed,dt,trained,gap,(hits>=2).sum(),((hits>=2)&remote).sum(),hits.max(),(i+1)*dt])
    return rows


if __name__=='__main__':
    batch(run,[(s,d,k) for s,d in trials for k in (0,1)],'again.csv',
          'seed dt trained gap refired remote_refired max_hits seconds')
