"""Small multiples of simulated flame and q, no interpolation in time."""
from play_q import out,np
from render import panel,Image,ImageDraw,FONTS,INK
from functools import lru_cache


@lru_cache(None)
def data(name):
    if name.startswith(('again','live')):
        return dict(frames=np.load(out/f'{name}.npy'))
    return dict(np.load(out/f'{name}.npz'))


def tile(name,mode,i):
    a=data(name)
    if mode=='stored':
        field=(.30-a['q'])*.45/.08
    else:
        tape=a[mode if mode in ('west','north') else 'frames']
        field=tape[i] if i<len(tape) else np.zeros((81,81))
        if mode=='arrival':
            field=field[0]
        if mode=='new':
            field=(a['q']-tape[min(i,len(tape)-1),1])*.45/.025
    return panel(field).resize((189,189),Image.Resampling.NEAREST)


def grid(path,title,rows,times,step,foot):
    frames=[]
    w=12+201*len(rows[0])
    h=64+220*len(rows)
    for i in times:
        im=Image.new('RGB',(w,h),'#f4f7f9')
        d=ImageDraw.Draw(im)
        def label(x,y,t,size=14):
            d.text((x,y),t,font=FONTS[size],anchor='mm',fill=INK)
        label(w//2,18,f'{title}    /    {(i+1)*step:.2f} s',16)
        for j,row in enumerate(rows):
            for k,(key,mode,text) in enumerate(row):
                x,y=12+201*k,58+220*j
                label(x+94,y-14,text)
                im.paste(tile(key,mode,i),(x,y))
        label(w//2,h-15,foot)
        frames.append(im.quantize(64))
    frames[0].save(path+'.gif',save_all=True,append_images=frames[1:],
                   duration=[85]*(len(frames)-1)+[1100],loop=0)
    data.cache_clear()


if __name__=='__main__':
    grid('play_q','Flame after a single launch',[
        [('trained','f','Learned stripe'),('slow','f','Painted 0.38'),('silent','f','Painted 0.46')],
        [('open','f','No divider'),('bend','f','Half wall 0.38'),('turn','f','Half wall 0.46')],
        [('lane','f','Fast lane'),('ring','f','Fast ring'),('fast','f','Learned fast strip')]],
        range(1,124,2),.1,'0.46 is outside the learning range. Bottom row uses different launches.')
    cols=[('none','No history'),('learnt','Learned strip'),('trim','Kept only x ≤ 28')]
    grid('compose','Where will the next pair write?',[
        [(n,'stored',t) for n,t in cols],
        [(n,'arrival','Flame') for n,t in cols],
        [(n,'new','New change in q') for n,t in cols]],range(1,66,2),.08,
        'Top · earlier memory     Bottom · brighter means more new writing')
    cols=[('first','Four pairs'),('cross','Then four across'),('repeat','Then four repeats')]
    grid('overwrite','Does a second experience erase the first?',[
        [(n,'stored',t) for n,t in cols],
        [(n,'west','From west') for n,t in cols],
        [(n,'north','From north') for n,t in cols]],range(40),.08,
        'Top · stored decrease in q     Below · flame on independent probes')
    grid('again','Flame after two central strikes',[
        [(f'again{k}_{gap}','f',f'{"Trained" if k else "Reset"} · {gap} s gap') for gap in (4.8,5.6,7.5)] for k in (0,1)],
        range(1,164,2),.1,'Same input in each column. Only the stored q field differs.')
    grid('live','Learning stays on   /   Two strikes 5.6 s apart',[
        [('livepair','f','Paired training'),('liveseparate','f','Unpaired training'),('livereset','f','No training')],
        [('liveonly','f','Keep centre only'),('liveexcept','f','Reset centre only'),('livepair','f','Paired reference')]],
        range(1,140,2),.1,'Bottom · remove stored changes before the first probe')
