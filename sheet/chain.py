"""One learned field affects the next, then read the second at fixed sites."""
from echoes import X,Y,Sheet,np,out,batch,learn,trials


def advance(s):
    low=s.flame<.30
    fired,light=s.step()
    up=low&(s.flame>=.30)
    s.q[up]=np.maximum(.22,s.q[up]-.01*np.maximum(0,light[up]-4.5))
    return fired


def history(seed,dt,condition):
    s=Sheet(seed=seed,dt=dt)
    top=(X==18)&(Y==18)
    bottom=(X==18)&(Y==62)
    if condition=='paired':
        learn(s,top|bottom)
    if condition=='apart':
        for _ in range(4):
            learn(s,top,1)
            learn(s,bottom,1)
    return s.q.copy()


def write(seed,dt,q,n):
    s=Sheet(seed=seed+20000,dt=dt)
    s.q[:]=q
    if n:
        learn(s,(Y==40)&((X==3)|(X==69)),n)
    return s.q.copy()


def read(q,x,y,seed,dt,film=False,gap=5.6):
    # Finite sheet with exact same dynamics, observer only counts glow onsets.
    s=Sheet(seed=seed+40000+x+100*y,dt=dt)
    s.q[:]=q
    mask=(X==x)&(Y==y)
    radius=np.hypot(X-x,Y-y)
    remote=(radius==15)&((X==x)|(Y==y))
    hits=np.zeros_like(X)
    above=np.zeros_like(mask)
    frames=[]
    peak=0
    for i in range(round(14/dt)):
        if i==0 or i==round(gap/dt):
            s.strike(mask)
        advance(s)
        new=s.flame>s.q-.02
        hits+=new&~above
        above=new
        if i>=round(gap/dt):
            peak=max(peak,s.flame[y,x])
        if film and (i+1)%round(.1/dt)==0:
            frames.append(s.flame.astype('float32'))
        if (i+1)*dt>gap and not s.flame.any():
            break
        if not film and (hits[remote]>=2).all():
            break
    return [q[y,x],peak,hits[y,x],(hits[remote]>=2).sum()],frames


def run(job):
    seed,dt,cond=job
    old=history(seed,dt,cond)
    rows=[]
    for n in (1,3):
        q=write(seed,dt,old,n)
        np.save(out/f'chain{seed}_{cond}_{n}.npy',q)
        for y in (30,50):
            for x in (36,39):
                film=seed==11 and y==30
                values,frames=read(q,x,y,seed,dt,film)
                if film:
                    np.save(out/f'probe{cond}_{n}_{x}.npy',frames)
                rows.append([seed,dt,cond,n,x,y,old[y,x],*values])
    return rows


if __name__=='__main__':
    batch(run,[(s,d,c) for s,d in trials for c in ('blank','paired','apart')],'chain.csv',
          'seed dt history n x y q_old q_final peak2 source_glows remote4')
