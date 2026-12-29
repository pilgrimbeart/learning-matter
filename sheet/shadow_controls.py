from shadow_test import tests,core,prepare,run,centre,advance,np,csv,out
import copy


def controls(seed,ms):
    gap=4800
    for n in (10,0):
        a=prepare(seed,ms,'pair',n)
        record=(seed,ms)==tests[0]
        t,h,e,f=run(a,ms,gap,n=2,record=record)
        mask=h[1]&core&(a.flame==0)
        b=copy.deepcopy(a)
        if n==0:
            b.strike(centre)
        after=[]
        seen=np.zeros_like(core)
        old=b.flame>b.q-.02
        for i in range(10000//ms):
            advance(b)
            light=b.flame>b.q-.02
            seen|=light&~old
            old=light
            if record and (i+1)%(50//ms)==0:
                after.append(light)
            if not b.flame.any():
                break
        assert not b.flame.any()
        if record:
            np.savez(out/f'control_{n}',before=f,after=after)
        yield [seed,ms,n,(t[1][core]>0).sum(),mask.sum(),(seen&core).sum(),(a.flame>0).sum()]


if __name__=='__main__':
    with open('shadow_controls.csv','w',newline='') as f:
        w=csv.writer(f,lineterminator='\n')
        w.writerow('seed ms pairs second_lit shadow later_lit residual_total'.split())
        for test in tests:
            w.writerows(controls(*test))
            f.flush()
