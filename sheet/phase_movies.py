"""Synchronised binary light movies. Bars preserve brief centre events."""
from turn_movies import panel,frame,label,ImageDraw,save
from phase import load,np
from phase_local import local
from phase_transfer import trial
from phase_patch import play
from phase_flash import trace

def movie(file,title,cols,names,taps,start,stop,step,note,edge=False):
    pics=[]
    delays=[]
    size=4 if len(cols)==4 else 5
    width=41*size
    W=(width+16)*len(cols)+10
    for i in range(start,stop,step):
        sec=(i+1)/100
        p=frame(W,width+164)
        label(W//2,21,title+'    /    %.2f s'%sec,17)
        label(W//2,48,note,12)
        d=ImageDraw.Draw(p)
        pause=False
        for j,(col,name,tap) in enumerate(zip(cols,names,taps)):
            x=13+j*(width+16)
            y=92
            label(x+width//2,74,name,14)
            z=col[i] if i<len(col) else np.zeros((41,41),bool)
            p.paste(panel(z,size),(x,y))
            cx=x+width//2
            cy=y+width//2
            d.rectangle((cx-5,cy-5,cx+5,cy+5),outline='white')
            if tap>=0 and 0<=i+1-tap<55:
                if edge:
                    a,b=x+6*size+2,y+23*size+2
                    d.ellipse((a-30,b-30,a+30,b+30),outline='white',width=2)
                    if j==1:d.rectangle((x,b-3,x+5,b+3),fill='#091729',outline='white')
                else:d.ellipse((cx-11,cy-11,cx+11,cy+11),outline='white',width=2)
                if i+1-tap<step:pause=True
            b=y+width+9
            d.rectangle((x,b,x+width-1,b+11),fill='#d6dfe7')
            for k in range(start,min(i+1,len(col))):
                xx=x+(k-start)*width//(stop-start)
                if col[k][20,20]:d.line((xx,b,xx,b+11),fill='#993d05',width=2)
            d.line((x+(i-start)*width//(stop-start),b-2,x+(i-start)*width//(stop-start),b+13),fill='#102339')
        label(W//2,width+139,'Gold = light   /   Square = centre   /   Dark bar = centre light over time',12)
        pics.append(p.quantize(48))
        delays.append(460 if pause or i==start else 75)
    save(file,pics,delays)

def repeat(frames,k):
    return [np.zeros((41,41),bool)]*(k-1)+[z for z in frames for _ in range(k)]

if __name__=='__main__':
    data=[local(2601,v,True) for v in [0,.4,.42,.48]]
    movie('phase_local','One tap as fuel recovers',[repeat(a[2],10) for a in data],
          ['No tap','40% fuel','42% fuel','48% fuel'],[a[0][0] for a in data],359,1299,10,
          'Ring = tap when the centre first reaches the stated fuel level')
    data=[play(load('6000'),0,r,film=True,cut=c)[1] for r,c in [(-1,0),(6,1),(6,0)]]
    movie('phase_edge','One more cell at the edge',[repeat(a,10) for a in data],
          ['No tap','83 cells','84 cells'],[-1,0,0],9,1999,20,
          'Ring = imposed disc at 0 s   /   Middle omits the leftmost site',True)
    base=trial(2501,5,film=True)
    leads=[0,2500,1000,100]
    t=base[0][1]
    cols=[repeat(trial(2501,5,u,t,True)[-1],5) if u else repeat(base[-1],5) for u in leads]
    movie('phase_transfer','A wave crosses fresh material',cols,
          ['No tap','2.5 s early','1.0 s early','0.1 s early'],[-1]+[round((t-u)/10) for u in leads[1:]],649,1169,5,
          'Left edge struck at 0 and 7 s   /   Ring = extra centre tap')
    times=[-1,404,405,450]
    cols=[[np.zeros((41,41),bool)]*389+[v[0] for v in trace(t)[0]] for t in times]
    movie('phase_flash','Near the light threshold',cols,['No tap','4.04 s','4.05 s','4.50 s'],
          times,389,809,3,'Ring = centre tap   /   Even the faintest emission is shown in gold')
