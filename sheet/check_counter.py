from replay_movies import events,data
from replay_check import orders,score
import numpy as np


def audit():
    diffs=[]
    forward=reverse=correct=pred=0
    for seed in range(80817,80820):
        a=data('counterplay',seed)
        for word in orders:
            r=a[word]
            times=dict(events(r))
            estimate={k:dict(events(a[k+str(i)]))[k] for i,k in enumerate(word[1:],1)}
            delta=[round(estimate[k]-times[k],5) for k in word[1:]]
            diffs.extend(delta)
            correct+=score(r,word)[1]
            pred+=int(all(np.sign(times[x]-times[y])==np.sign(estimate[x]-estimate[y])
                          for x in estimate for y in estimate))
            left=a[word[1:]]
            forward+=score(left,word)[1]
            reverse+=score(left,'A'+word[:0:-1])[1]
            print(seed,word,delta,''.join(k for k,t in events(r)),''.join(k for k,t in events(left)))
    assert len(diffs)==54 and max(map(abs,diffs))==0
    assert (pred,correct,forward,reverse)==(18,13,0,14)
    print('exact',diffs.count(0.),'of',len(diffs),'max',max(map(abs,diffs)),'same ranking',pred,'strict',correct,'omit forward/reverse',forward,reverse)


def fixed():
    for slot in (1,2,3):
        wins=ties=last=0
        for seed in range(80839,80842):
            a=data('fixed_slot',seed)
            for w in orders:
                r=a[w+str(slot)]
                t=dict(events(r))
                others=[t[k] for k in w[1:] if k!=w[slot]]
                wins+=int(t[w[slot]]<min(others))
                ties+=int(t[w[slot]]==min(others))
                last+=int(t[w[slot]]>max(others))
        assert (wins,ties,last)==[(8,1,0),(11,1,1),(0,0,18)][slot-1]
        print(slot,wins,ties,last)


if __name__=='__main__':
    audit()
    fixed()


def old_trials():
    errors=[]
    for seed in [1103,1109,1117,1123]:
        a=data('blind_order',seed)
        b=data('split_lessons',seed)
        for word in orders:
            for j,k in enumerate(word[1:],1):
                errors.append(abs(dict(events(a[word]))[k]-dict(events(b[k+str(j)]))[k]))
    assert len(errors)==72 and max(errors)==0
    print('Original matched set',len(errors),'exact',errors.count(0),'max error',max(errors))
    for seed in range(80907,80910):
        for word,r in data('split_lessons',seed).items():
            print('Shuffled',seed,word,events(r))


if __name__=='__main__':
    old_trials()
    for seed in [1103,1109,1117,1123]:
        a=data('middle_start',seed)
        print('Restart',seed,[(w,events(a[w+'C'])) for w in ['blank','ACBD','ACDB']])
        for word in ('ACBD','ACDB'):
            assert ''.join(k for k,t in events(a[word+'C']))=='CA'+word[2:]
    for seed in range(80907,80910):
        for word in ('ABCD','ADCB'):
            assert score(data('split_lessons',seed)[word],word)[1]
    from PIL import Image
    import re
    links=re.findall(r'!\[.*?\]\((.*?\.gif)\)',open('COUNTERS.md').read())
    assert len(set(links))==5
    for gif in links:
        with Image.open(gif) as im:
            assert im.n_frames==40 and im.info['loop']==0
    print('All counterexamples and five films checked.')
