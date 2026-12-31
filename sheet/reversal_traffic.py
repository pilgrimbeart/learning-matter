from reversal_controls import *
from offspring_movies import frame,label,save,tile

def test(t,rule,tag,w):
    seed,ms,first=t
    s=Sheet(41,seed,ms/1000)
    s.q[:]=maps(*t,rule)[12]
    before=stats(s.q,first)[0]
    history=[s.q.copy()]
    for i in range(5):
        if i:
            axis=first^int(tag!='single_same')
            mask=axis if tag=='opposite' else (left if axis==0 else left.T)
            wave(s,rule,mask,seed*1000+12+i)
            history.append(s.q.copy())
        lag=''
        if i==4:
            a,b=compare(s.q,first,seed*1000+501,ms)
            lag=b-a
            if rule=='adaptive':
                assert np.array_equal(s.q,np.load(out/f'challenge_{seed}_{ms}_{rule}_{tag}.npy'))
        w.writerow([*t,rule,tag,i,stats(s.q,first)[0]/before,lag])
    return history

def film(data):
    pics=[];delays=[]
    for i in range(5):
        p=frame(722,456)
        label(361,22,f'Does ordinary traffic erase the line?    /    {i} more waves',17)
        for j,name in enumerate(['Fast passive','25% per event','Adaptive']):
            x=150+j*195
            label(x+82,56,name,14)
            for k,tag in enumerate(['single_other','opposite']):
                y=74+174*k
                if j==0:label(76,y+80,['Top only','Top + bottom'][k],14)
                p.paste(tile((.30-data[j,tag][i])/.08,2),(x,y))
        label(361,434,'Stored change from 0 to 0.08    /    Same vertical training before the new inputs',12)
        pics.append(p.quantize(48));delays.append(900)
    save('reversal_traffic',pics,delays)
if __name__=='__main__':
    with open('reversal_traffic.csv','w',newline='') as f:
        w=csv.writer(f,lineterminator='\n')
        w.writerow('seed ms first rule case count retention advantage_old_ms'.split())
        for t in control_tests:
            data={}
            for j,rule in enumerate(['fast','discount','adaptive']):
                for tag in ['single_same','single_other','opposite']:
                    data[j,tag]=test(t,rule,tag,w)
            if t==control_tests[0]:film(data)
            f.flush()
