from signal_movies import save,field,label,Image,ImageDraw,out,np
from night_movies import draw


def control():
    rows=[]
    for h in ('blank','paired'):
        row=[]
        for m,txt in [('normal','Original'),('target','Swap target'),('neighbours','Swap others')]:
            data=np.load(out/f'fuel{m}_{h}.npz')
            row.append((f'{txt} · {data["fuel"]:.2f}',data['frames']/510))
        rows.append(row)
    draw('fuel',[1,2,3],rows,range(1,90,2),'Return flame   /   Time since second strike',
         'Top · blank   /   Below · paired   /   Numbers give target fuel',.1,181)


def movie():
    lags=(-1.6,0,1.6,'blank')
    films=[{c:dict(np.load(out/f'option{c}_{lag}.npz')) for c in ('point','twin')} for lag in lags]
    frames=[]
    times=[]
    n=171
    for i in range(1,213,2):
        t=(i+1)/10
        im=Image.new('RGB',(749,673),'#f4f7f9')
        d=ImageDraw.Draw(im)
        label(d,374,19,f'Both sites on the right receive the same strike at 12.1 s   /   {t:.1f} s',16)
        for k,name in enumerate(['South first','Together','North first','Untrained']):
            x=12+186*k
            label(d,x+85,46,name)
            field(im,x,60,(.30-films[k]['point']['q'])*.45/.08,n)
            for j,c in enumerate(('point','twin')):
                u=264+j*202
                tape=films[k][c]['frames']
                field(im,x,u,tape[i]/510 if i<len(tape) else np.zeros((81,81)),n)
                for y in (28,52):
                    v=u+round(y*n/81)
                    pos=x+n-1
                    d.line([pos,v-4,pos,v+4],fill='#ffd75e',width=4)
                    if 12.1<t<13:
                        d.ellipse((pos-5,v-5,pos+5,v+5),outline='#eb8031',width=3)
                for y in ([40] if j==0 else [28,52]):
                    v=u+round(y*n/81)
                    if t<1:
                        d.ellipse((x-5,v-5,x+5,v+5),outline='#eb8031',width=3)
        label(d,374,248,'One left launch · flame')
        label(d,374,450,'Two simultaneous left launches · flame')
        label(d,374,655,'Top · stored q change     /     Yellow · right input sites     /     Orange · strike')
        frames.append(im.quantize(48))
        times.append(150 if 11.9<=t<15 else 63)
    times[-1]=700
    save('options',frames,times)


if __name__=='__main__':
    control()
    movie()
