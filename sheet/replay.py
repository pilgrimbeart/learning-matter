"""Does A on its own extend a mark left by A and B?"""
from lens import OUT, Sheet, episode, np, csv


def run(seed,dt,sign,trained,writer):
    s=Sheet(seed=seed+20000,dt=dt)
    if trained:
        s.q[:]=np.load(OUT/f'{seed}_{sign}_0.npz')['q']
    frames=[]
    for i in range(5):
        if i:
            s.rng = np.random.default_rng(seed+20000+(i-1)*1000)
            watching = seed == 11
            result = episode(s,sign,film=watching,with_b=False)
            if watching:
                frames.append(result['frames'])
        change = np.abs(s.q[30:51]-.30)
        writer.writerow([seed,sign,trained,i,change[:,38:43].mean(),
                         (change[:,28:33].mean()+change[:,48:53].mean())/2])
    if frames:
        np.save(OUT/f'replay{sign}_{trained}.npy',np.concatenate(frames))


if __name__ == '__main__':
    with open('replay.csv','w') as f:
        writer=csv.writer(f,lineterminator='\n')
        writer.writerow(['seed','sign','trained','extra','middle','flanks'])
        for seed,dt in [(11,.005),(23,.005),(47,.0025)]:
            for sign in (-1,1):
                for trained in (True,False):
                    run(seed,dt,sign,trained,writer)
                    f.flush()
