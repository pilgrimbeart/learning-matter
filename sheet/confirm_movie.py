"""Common-time display for four independent continuous histories."""
from signal_movies import save,field,label,Image,ImageDraw,out,np,csv
from render import FONTS


def movie():
    conditions=['separate','south','together','north']
    names=['Well separated','South first','Together','North first']
    results={'U':'Upper','D':'Lower','UD':'Both','-':'Neither'}
    data=[dict(np.load(out/f'confirm{k}0.npz')) for k in conditions]
    rows=list(csv.DictReader(open('confirm.csv')))
    records=[next(r for r in rows if r['history']==k and r['seed']=='701' and r['read']=='1') for k in conditions]
    gap=float(records[0]['gap'])
    frames=[]
    times=[]
    n=175
    for i in range(1,213,2):
        t=(i+1)/10
        im=Image.new('RGB',(778,533),'#f4f7f9')
        d=ImageDraw.Draw(im)
        label(d,389,21,'Stored change after eight training strikes',20)
        for k,title in enumerate(names):
            x=13+192*k
            label(d,x+87,50,title,16)
            field(im,x,65,(.30-data[k]['q'])*.45/.08,n)
            for y in (67,237):
                d.ellipse((x+82,y-5,x+92,y+5),outline='#a0b7bc',width=2)
            tape=data[k]['frames']
            field(im,x,291,tape[i]/510 if i<len(tape) else np.zeros((81,81)),n)
            for xx,y,event in [(x,378,0),(x+n-1,352,gap),(x+n-1,404,gap)]:
                d.line((xx,y-4,xx,y+4),fill='#ffd75e',width=4)
                if event<t<event+.8:
                    d.ellipse((xx-6,y-6,xx+6,y+6),outline='#e78428',width=3)
            if t>=gap+1:
                d.rounded_rectangle((x,476,x+n,505),radius=6,fill='#14364d')
                d.text((x+87,491),results[records[k]['side']],anchor='mm',font=FONTS[16],fill='white')
        label(d,389,268,f'Flame    /    Left at 0 s, both right sites at {gap:.2f} s    /    {t:.1f} s',16)
        label(d,389,519,'Circles · training   Yellow · test   Labels · launches within 1 s')
        frames.append(im.quantize(64))
        times.append(135 if gap-.35<t<gap+3 else 62)
    times[-1]=1400
    save('confirm',frames,times)


if __name__=='__main__':
    movie()
