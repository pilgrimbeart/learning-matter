from play_q import X,Y,episode,Sheet,np,out,trials,batch,learn


def memory(job):
    seed,dt,group=job
    base=np.full(X.shape,.30)
    film=seed==11
    rows=[]
    def fresh(q,offset=0):
        s=Sheet(seed=seed+20000+offset,dt=dt)
        s.q[:]=q
        return s
    if group==0:
        vertical=(X==40)&(abs(Y-40)==22)
        horizontal=(Y==40)&(abs(X-40)==22)
        original=learn(Sheet(seed=seed,dt=dt),vertical)
        for name,q in [('blank',base),('first',original),('repeat',learn(fresh(original),vertical)),
                       ('cross',learn(fresh(original),horizontal))]:
            data=dict(q=q)
            times=[]
            for a,mask in [('west',(X==18)&(Y==40)),('north',(X==40)&(Y==18))]:
                run=episode(fresh(q,100),0,source=mask,film=film)
                times.append(run['time'][39:42,39:42].mean())
                if film:
                    data[a]=run['frames'][:45,0]
            if film:
                np.savez(out/f'{name}.npz',**data)
            rows.append([seed,dt,name,*times,times[1]-times[0],np.sum(.30-q),int((q>original).sum())])
    else:
        mask=(Y==40)&((X==3)|(X==69))
        left=(X==18)&(abs(Y-40)==22)
        trained=learn(Sheet(seed=seed,dt=dt),left)
        painted=np.where((abs(Y-40)<=2)&(X<=28),.22,.30)
        window=(abs(X-36)<=10)&(abs(Y-40)>=5)&(abs(Y-40)<=18)
        for name,q in [('none',base),('paint',painted),('learnt',trained),
                       ('trim',np.where(X<=28,trained,.30))]:
            s=fresh(q)
            run=episode(s,-1,source=mask,film=film,with_b=False)
            weight=(q-s.q)*window
            cx=(X*weight).sum()/weight.sum()
            if film:
                np.savez(out/f'{name}.npz',q=q,frames=run['frames'][:70,:2])
            rows.append([seed,dt,name,cx,weight.sum(),np.sum(weight*(q==.30))])
    return rows


if __name__=='__main__':
    batch(memory,[(s,d,1) for s,d in trials],'compose.csv',
          'seed dt case centre_x new_write virgin_write')
    batch(memory,[(s,d,0) for s,d in trials],'overwrite.csv',
          'seed dt case west north lead total_mark cells_above_first_q')
