from turn import load,tips,advance,copy,np,csv,out,X,Y
sites=[(9,22),(11,18),(7,26),(1,22),(20,20),(35,20)]


def play(s,site,n=2400):
    accepted=False
    if site:
        x,y=site
        accepted=s.strike((X==x)&(Y==y)).any()
    z=s.flame>s.q-.02
    times=[]
    film=[]
    winds=[]
    for i in range(1,n+1):
        advance(s)
        new=s.flame>s.q-.02
        if new[20,20] and not z[20,20]:
            times.append(i)
        z=new
        if i%10==0:
            film.append(z)
            winds.append(tips(s))
        if not s.flame.any():
            break
    return i,accepted,int(s.flame.any()),times,film,winds


def stats(a):
    i,accepted,active,times,film,winds=a
    end=[tuple(sum(t[2]==sign for t in frame) for sign in (1,-1)) for frame in winds[-100:]]
    return [int(accepted),i,active,len(times),' '.join(map(str,times)),
            sum(p>0 for p,m in end),sum(m>0 for p,m in end),sum(p+m>=2 for p,m in end)]


def scan():
    base=load('6000')
    with open('turn_scan.csv','w',newline='') as f:
        w=csv.writer(f,lineterminator='\n')
        w.writerow('offset x y accepted elapsed active returns times plus minus multiple changed'.split())
        for offset in range(0,600,50):
            for site in [None]+sites:
                a=play(copy.deepcopy(base),site)
                if site is None:
                    ref=np.array(a[4])
                changed=not np.array_equal(a[4],ref)
                row=[offset,*(site or (-1,-1)),*stats(a),int(changed)]
                w.writerow(row)
                np.save(out/f'{offset}_{row[1]}_{row[2]}',a[4])
                if not a[2] or row[-3]>70 or row[-2]>70:
                    print(*row,flush=True)
            f.flush()
            for _ in range(50):
                advance(base)


if __name__=='__main__':
    scan()
