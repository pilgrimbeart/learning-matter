from balance import run,writer,tests,csv

if __name__=='__main__':
    with open('outer_balance.csv','w',newline='') as f:
        w=writer(f)
        for s,dt in tests:
            run(w,s,dt,'outer')
            f.flush()
