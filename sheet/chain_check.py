from chain import read,write,history,X,Y,batch,np,out

fresh=[(211,.005),(317,.005),(439,.0025)]
lane=(X>=10)&(X<=26)&(abs(Y-40)<=3)


def check(job):
    seed,dt,group=job
    old=np.load(out/f'history{seed}.npy')
    before={'full':old,'empty':np.full_like(old,.30),'lane':np.where(lane,old,.30),
            'cut':np.where(lane,.30,old),'alone':old}[group]
    q=write(seed,dt,before,0 if group=='alone' else 3)
    rows=[]
    for gap in ((5.6,5.4,5.8) if group in ('empty','full') else (5.6,)):
        for x in (36,39):
            values,frames=read(q,x,30,seed,dt,seed==211 and gap==5.6,gap)
            if frames:
                np.savez(out/f'check{group}_{x}.npz',before=before,q=q,frames=frames)
            rows.append([seed,dt,group,gap,x,before[30,x],*values])
    return rows


def prepare(job):
    s,d=job
    np.save(out/f'history{s}.npy',history(s,d,'paired'))


if __name__=='__main__':
    from concurrent.futures import ProcessPoolExecutor
    with ProcessPoolExecutor(3) as pool:
        list(pool.map(prepare,fresh))
    batch(check,[(s,d,g) for s,d in fresh for g in ('lane','cut','full','empty','alone')],
          'chain_check.csv','seed dt group gap x q_before q_final peak2 source_glows remote4')
