"""Synchronised replays. All glyphs are observer annotations."""
from PIL import Image,ImageFont,ImageDraw
from pairs import out,sites,np,csv

navy='#102339'
white='#f3f7fa'
side=196
font=lambda n: ImageFont.truetype('DejaVuSans-Bold.ttf',n)
fonts={n:font(n) for n in (12,13,14,16,19)}
def text(d,x,y,s,n=14,c=navy,anchor='mm'):
    d.text((x,y),s,font=fonts[n],fill=c,anchor=anchor)


def board(frame):
    flame,mark=frame.astype(float)/255
    rgb=np.array([9,23,41])+flame[:,:,None]*[350,202,48]+mark[:,:,None]*[67,220,345]
    return Image.fromarray(rgb.clip(0,255).astype('uint8')).resize((side,side),0)


def marker(d,x,y,letter,active=False,source=False):
    a,b=sites[letter]
    a=x+(a+.5)*side/81
    b=y+(b+.5)*side/81
    rect=(a-5,b-5,a+5,b+5)
    if source:
        d.rectangle(rect,fill='#fc7868',outline=white,width=1)
    else:
        d.ellipse(rect,fill=white if active else navy,outline=navy if active else white,width=2)
    if letter in 'ABCD' and len(letter)==1:
        text(d,a,b-16,letter,12,white)


def records(file,probe):
    with open(file+'.csv') as f:
        return {r['history']:r for r in csv.DictReader(f) if r['seed']=='101' and r['probe']==probe}


def movie(cross,untouched=False):
    if cross:
        names=['blank','AD','BC','diagonals']
        labels=['Fresh sheet','A + D only','B + C only','Both pairs']
        title='Which pair speeds up the trip from A to D?'
        filename='other_pair'
        suffix='new_A'
        records_by_name=records(filename,'A')
    else:
        names=['separate','rows','columns','diagonals']
        labels=['Separate taps','Rows','Columns','Diagonals']
        title='One new tap in the middle'
        filename='pairs'
        suffix='M'
        records_by_name=records(filename,'M')
    if untouched:
        names=['blank','apart','once','together']
        labels=['Fresh sheet','Separately','Together once','Together twice']
        title='Train at B and C, then tap A and listen at D'
        filename='untouched'
        records_by_name.update(records(filename,'A'))
    runs=[np.load(out/f'{n}_{suffix}.npy') for n in names]
    frames=[]
    for i in range(72 if cross else 49):
        t=(i+1)/10
        pic=Image.new('RGB',(844,380),white)
        d=ImageDraw.Draw(pic)
        text(d,14,20,title,19,anchor='lm')
        text(d,830,20,f'{t:.1f} s',16,anchor='rm')
        for k,name in enumerate(names):
            x=12+208*k
            y=76
            c=x+side//2
            text(d,c,54,labels[k],16)
            pic.paste(board(runs[k][i]),(x,y))
            r=records_by_name[name]
            if cross:
                for p in 'ABCD':
                    marker(d,x,y,p,t>=float(r[p]),p=='A')
                arrival=float(r['D'])
                text(d,c,297,'D lights at '+format(arrival,'.3f')+' s' if t>=arrival else 'Waiting for D',14)
                text(d,c,322,{'blank':'No training','AD':'B and C separately','BC':'A and D separately','diagonals':'AD then BC','apart':'B, C, B, C','once':'B + C','together':'B + C, B + C'}[name],12)
            else:
                for p in list(sites)[:8]:
                    marker(d,x,y,p,t>=float(r[p]))
                for j,(label,pp) in enumerate([('N / S',['N','S']),('E / W',['E','W']),('Diagonal',['NE','SE','SW','NW'])]):
                    val=np.mean([float(r[p]) for p in pp])
                    text(d,x+9,289+20*j,label,13,anchor='lm')
                    text(d,x+side-9,289+20*j,f'{val:.3f} s' if max(float(r[p]) for p in pp)<=t else '…',13,anchor='rm')
        text(d,422,359,'Gold = flame     /     Blue = change in q     /     White dots = first light reached     /     '+('Square = A tap' if cross else 'Times are group means'),13)
        frames.append(pic.quantize(112))
    lo,hi=(48,58) if cross else (24,35)
    write(filename,frames,[200 if lo<=i<=hi else 70 for i in range(len(frames))])


def write(name,frames,times):
    times[-1]=1700
    frames[0].save(name+'.gif',save_all=True,append_images=frames[1:],duration=times,loop=0)


if __name__=='__main__':
    import sys
    movie('cross' in sys.argv or 'untouched' in sys.argv,'untouched' in sys.argv)
