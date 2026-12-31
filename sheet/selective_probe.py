from selective_movies import *
from offspring_read import read
def probe_movie():
    t=(3202,10,0)
    pairs=[]
    for k,n in [('pair',12),('alternating',12),('alternating',24)]:
        q=load(t,'gentle',k)[n]
        films=[[],[]]
        arr=compare(q,0,3202501,10,films)
        pairs.append((q,films,arr))
    pics=[];delays=[]
    for i in range(40):
        p=frame(722,611)
        label(361,20,f'Which direction is faster?    /    {(i+1)/10:.1f} s',18)
        label(361,48,'Probe identical copies of each recovered sheet with learning frozen',13)
        for k,name in enumerate(['Old axis','Stored change','New axis']):
            label(257+178*k,75,name,14)
        for j,(q,f,arr) in enumerate(pairs):
            y=92+j*157
            label(82,y+29,['12 pairs','12 singles','24 singles'][j],15)
            label(82,y+55,'V   '+(f'{arr[0]} ms' if (i+1)*100>=arr[0] else 'waiting'),12)
            label(82,y+76,'H   '+(f'{arr[1]} ms' if (i+1)*100>=arr[1] else 'waiting'),12)
            if (i+1)*100>=max(arr):label(82,y+105,'V first' if arr[0]<arr[1] else 'H first' if arr[1]<arr[0] else 'Tie',14)
            for k,arr0 in enumerate([f[0][i][0]/.45,(.30-q)/.06,f[1][i][0].T/.45]):
                x=196+178*k
                p.paste(tile(arr0,2 if k==1 else 0,k=3),(x,y))
                if k!=1:
                    u,b=[(x+61,y+112),(x+112,y+61)][k//2]
                    ImageDraw.Draw(p).rectangle((u-5,b-5,u+5,b+5),outline='white')
        label(361,558,'Old = vertical (V)    /    New = horizontal (H)    /    Squares are detectors',13)
        label(361,584,'Gold shows flame up to 0.45    /    White shows 0.30 − q up to 0.06',12)
        pics.append(p.quantize(48));delays.append(350 if 26<=i<=33 else 80)
    save('selective_probe',pics,delays)

def swap_movie():
    t=(3202,10,0)
    a=load(t,'gentle','pair')[12]
    b=load(t,'gentle','alternating')[12]
    band=abs(Y-20)<=1
    arms=[a,np.where(band,b,a),np.where(band,a,b),b]
    pics=[];delays=[]
    shots=[]
    for q in arms:
        f=[[],[]]
        arr=compare(q,0,3202501,10,f)
        shots.append((f,arr))
    for i in range(40):
        p=frame(752,552)
        label(376,19,f'Exchange three rows    /    {(i+1)/10:.1f} s',18)
        label(376,47,'The outer sheets are unchanged. The two inner sheets have exchanged rows 19–21.',13)
        for j,(f,arr) in enumerate(shots):
            x=35+j*184
            label(x+61,77,['Pairs','Pairs + single strip','Singles + pair strip','Singles'][j],13)
            for k,field in enumerate([(.30-arms[j])/.06,f[0][i][0]/.45,f[1][i][0].T/.45]):
                y=96+133*k
                p.paste(tile(field,2 if k==0 else 0,k=3),(x,y))
                d=ImageDraw.Draw(p)
                if k:
                    u,b=[(x+61,y+112),(x+112,y+61)][k-1]
                    d.rectangle((u-4,b-4,u+4,b+4),outline='white')
                elif j in (1,2):d.rectangle((x,y+56,x+122,y+66),outline='#ffa52d')
            label(x+61,501,('V first' if arr[0]<arr[1] else 'H first' if arr[0]>arr[1] else 'Tie') if (i+1)*100>=max(arr) else 'Waiting',13)
        label(376,530,'Top = stored change    /    Middle = vertical probe    /    Bottom = horizontal probe',13)
        pics.append(p.quantize(48));delays.append(320 if 26<=i<=33 else 80)
    save('selective_swap',pics,delays)
if __name__=='__main__':
    probe_movie()
    swap_movie()
