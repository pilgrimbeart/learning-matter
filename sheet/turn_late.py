from turn_scan import *


def late():
    base=load('late23000')
    with open('turn_late.csv','w',newline='') as f:
        w=csv.writer(f,lineterminator='\n')
        w.writerow('offset x y accepted elapsed active returns times plus minus multiple end'.split())
        for offset in range(0,600,50):
            for site in [None,(1,20),(4,23),(8,20)]:
                a=play(copy.deepcopy(base),site,3000-offset)
                row=[offset,*(site or (-1,-1)),*stats(a),offset+a[0]]
                w.writerow(row)
                np.save(out/f'late_{offset}_{row[1]}_{row[2]}',a[4])
                if site is None:
                    assert row[-1]==1549
                elif row[-1]!=1549:
                    print(*row,flush=True)
            f.flush()
            for _ in range(50):
                advance(base)


if __name__=='__main__':
    late()
