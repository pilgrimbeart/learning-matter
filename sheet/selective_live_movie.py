from selective_movies import *
def live_movie():
    data=[np.load(out/f'live_3202_10_{j}.npy') for j in [0,1]]
    pics=[];delays=[]
    for n in range(13):
        p=frame(596,378)
        label(298,20,f'Does reading erase the line?    /    {n} reads',18)
        label(298,48,'One probe every 15 s    /    Learning remains enabled',13)
        for k,name in enumerate(['Along the old line','Across the old line']):
            x=51+k*287
            label(x+102,78,name,14)
            q=data[k][n]
            p.paste(tile((.30-q)/.06,2,k=5),(x,98))
            u,b=[(x+102,115),(x+17,200)][k]
            ImageDraw.Draw(p).ellipse((u-6,b-6,u+6,b+6),outline='#ffa52d')
            label(x+102,326,'%.0f%% retained'%(100*(.30-q[v]).mean()/(.30-data[k][0][v]).mean()),15)
        label(298,356,'Ring = read stimulus    /    White at 0.30 − q ≥ 0.06',13)
        pics.append(p.quantize(48));delays.append(425 if n else 1100)
    save('selective_live',pics,delays)

def controls_movie():
    t=(3202,10,0)
    pics=[];delays=[]
    for n in range(13):
        p=frame(730,501)
        label(365,20,f'How much to forget in weak light?    /    {n} inputs',18)
        label(365,48,'Each rule learns the first vertical line from 12 matching examples.',13)
        for k,(rule,title) in enumerate([('discount','25% loss'),('gentle','5% loss'),('gate','No loss')]):
            x=131+k*202
            label(x+82,77,title,15)
            for j,kind in enumerate(['pair','alternating']):
                y=98+j*179
                if k==0:label(64,y+82,['Together','Alternating'][j],13)
                q=load(t,rule,kind)[n]
                p.paste(tile((.30-q)/.06,2,k=4),(x,y))
        label(365,467,'New input from top and bottom    /    Stored change after recovery    /    White at 0.06',13)
        pics.append(p.quantize(48));delays.append(410 if n else 1200)
    save('selective_controls',pics,delays)
if __name__=='__main__':
    live_movie()
    controls_movie()
