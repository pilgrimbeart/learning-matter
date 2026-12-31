from selective_reads import *
if __name__=='__main__':
    series('selective_flat',[(t,'flat',[('pair',0,12),('alternating',0,12)]) for t in controls])
    with open('selective_flat_read.csv','w',newline='') as f:
        w=write_header(f)
        for t in controls:
            for k in ['pair','alternating']:
                probe(w,t,'flat',k,0,12,load(t,'flat',k)[12],'full')
            f.flush()
