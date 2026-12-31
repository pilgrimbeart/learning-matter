from turn import save,load,advance,csv,np,copy,out
from turn_scan import sites,play,stats


def extinction():
    s=load('6000')
    tail=[]
    for i in range(1,24550):
        advance(s)
        if i%10==0 and i>=21800:
            tail.append(s.flame>s.q-.02)
        if i in (22000,23000,24000,24200):
            save(s,'late'+str(i))
    assert not s.flame.any()
    np.save(out/'end',tail)
    save(s,'dead')


def restart():
    s=load('dead')
    with open('turn_restart.csv','w',newline='') as f:
        w=csv.writer(f,lineterminator='\n')
        w.writerow('delay x y min_fuel accepted elapsed active returns times plus minus multiple'.split())
        for i in range(1401):
            if i in (0,200,400,600,1400):
                for site in sites:
                    a=play(copy.deepcopy(s),site,3000)
                    w.writerow([i,*site,s.energy.min(),*stats(a)])
                    np.save(out/f'restart_{i}_{site[0]}',a[4])
                    if a[2] or a[0]>1000:
                        print('restart',i,site,stats(a),flush=True)
                f.flush()
            advance(s)


if __name__=='__main__':
    extinction()
    restart()
