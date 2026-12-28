from play_q import Sheet,learn,X,Y,mid,np,out,batch


def run(job):
    seed,dt,group=job
    train=Sheet(seed=seed,dt=dt)
    top=(X==40)&(Y==18)
    bottom=(X==40)&(Y==62)
    if group:
        for _ in range(4):
            learn(train,top,1)
            learn(train,bottom,1)
        fields={'separate':train.q}
    else:
        q=learn(train,top|bottom)
        fields={'reset':np.full_like(q,.30),'pair':q,'only':np.where(mid,q,.30),'except':np.where(mid,.30,q)}
    rows=[]
    for name,q in fields.items():
        s=Sheet(seed=seed+30000,dt=dt)
        s.q[:]=q
        hits=s.strike(mid).astype(int)
        frames=[]
        for i in range(round(18/dt)):
            if i==round(5.6/dt):
                hits+=s.strike(mid)
                centre=s.q[40,40]
            low=s.flame<.30
            fired,light=s.step()
            hits+=fired
            rise=low&(s.flame>=.30)
            s.q[rise]=np.maximum(.22,s.q[rise]-.01*np.maximum(0,light[rise]-4.5))
            if seed==101 and (i+1)%round(.1/dt)==0:
                frames.append(s.flame.astype('float32'))
            if (i+1)*dt>5.6 and not s.flame.any():
                break
        if seed==101:
            np.save(out/f'live{name}.npy',frames)
        rows.append([seed,dt,name,q[40,40],centre,(hits>=2).sum(),((hits>=2)&(np.hypot(X-40,Y-40)>=15)).sum()])
    return rows


if __name__=='__main__':
    batch(run,[(s,d,k) for s,d in [(101,.005),(137,.005),(179,.0025)] for k in (0,1)],
          'play_check.csv','seed dt case trained_q before_second_q refired remote_refired')
