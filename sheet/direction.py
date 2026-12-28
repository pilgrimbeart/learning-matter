from lens import Sheet, np, OUT, A, X, Y, episode, csv

area = np.s_[30:51,38:43]
sources = dict(A=A, north=(X==40)&(Y==18), northwest=(X==24)&(Y==24))
if __name__ == '__main__':
    with open('direction.csv','w') as f:
        writer=csv.writer(f,lineterminator='\n')
        writer.writerow(['seed','source','trained','possible'])
        for seed,dt in [(11,.005),(23,.005),(47,.0025)]:
            for name,source in sources.items():
                for trained in (True,False):
                    s=Sheet(seed=seed+10000,dt=dt)
                    if trained:
                        s.q[:]=np.load(OUT/f'{seed}_-1_0.npz')['q']
                    result=episode(s,0,source=source,film=(seed==11 and trained))
                    possible=np.minimum(s.q-.22, .01*np.maximum(result['light']-4.5,0))
                    writer.writerow([seed,name,trained,possible[area].mean()])
                    f.flush()
                    if seed==11 and trained:
                        np.save(OUT/f'{name}.npy', result['frames'])
