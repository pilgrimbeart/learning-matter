from echoes import Sheet,X,Y,np,batch,out,trials
from chain import advance
left=(X==0)&(Y==40)
right=(X==80)&(Y==40)
inside=(X>8)&(X<72)


def probe(q,seed,dt,gap,film=False,live=False,reverse=False):
    s=Sheet(seed=seed+81000,dt=dt)
    s.q[:]=q
    a,b=(right,left) if reverse else (left,right)
    x0=80 if reverse else 0
    x1=80-x0
    s.strike(a)
    when=None
    fuel=None
    tip=None
    peak=0
    hits=np.zeros_like(X)
    prev=np.zeros_like(a)
    frames=[]
    for i in range(round(25/dt)):
        if gap and i==round(gap/dt):
            fuel=s.energy[40,x1]
            tip=s.q[40,x1]
            assert s.strike(b).any()
        if live:
            fired=advance(s)
        else:
            fired,_=s.step()
        if when is None and fired[40,x1]:
            when=(i+1)*dt
        new=s.flame>s.q-.02
        hits+=new&~prev
        prev=new
        if gap and i>=round(gap/dt):
            peak=max(peak,s.flame[40,x1])
        if film and (i+1)%round(.1/dt)==0:
            frames.append((np.minimum(1,s.flame*2)*255).astype('uint8'))
        if i>=round(gap/dt) and not s.flame.any():
            break
    assert when is not None
    return [when,fuel,tip,peak,hits[40,x1],hits[40,x0],(hits>=2).sum()],frames


def run(job):
    seed,dt,condition=job
    old=np.load(out/f'q{seed}.npy')
    q=np.full_like(old,.30)
    if condition!='blank':
        q[inside]=(old if condition=='along' else old.T)[inside]
    rows=[]
    for gap in (0,11.4,12.1,12.9):
        result,frames=probe(q,seed,dt,gap,seed==11)
        if frames:
            np.savez(out/f'back{gap}_{condition}.npz',q=q,frames=frames)
        rows.append([seed,dt,condition,gap,*result])
    return rows


if __name__=='__main__':
    batch(run,[(s,d,k) for s,d in trials for k in ('blank','along','across')],'return_wave.csv',
          'seed dt mode gap arrival fuel q_tip peak2 tip_glows source_glows area2')
