from fork import tests,Sheet,left,band,window,X,Y,np,batch,out
from chain import read,learn


def run(job):
    seed,dt,name=job
    base=np.load(out/f'forkQ{seed}_{name}.npy')
    rows=[]
    if name in ('both','reverse'):
        for condition,mask in [('neither',X<0),('top',Y<37),('bottom',Y>43),('both',~band)]:
            s=Sheet(seed=seed+160000,dt=dt)
            s.q[:]=np.where(mask,base,.30)
            before=s.q.copy()
            learn(s,left,1)
            rows.append([seed,dt,name,condition,(before-s.q)[window].sum(),'', '', '', ''])
    s=Sheet(seed=seed+160000,dt=dt)
    s.q[:]=base
    for n in (0,8):
        if n:
            learn(s,left,n)
        values,frames=read(s.q,60,40,seed,dt,seed==811,5.4)
        if frames:
            np.savez(out/f'third{name}{n}.npz',q=s.q,frames=frames)
        rows.append([seed,dt,name,f'read{n}',(base-s.q)[window].sum(),*values])
    return rows


if __name__=='__main__':
    batch(run,[(s,d,k) for s,d in tests for k in ('both','reverse','upper','lower','empty')],
          'third.csv','seed dt history mode new_write q peak2 glows remote4')
