"""Show replay and predicted first-crossing changes for new directions."""
from lens_movie import xs, place, panel, base, mapped, save, OUT, np, blue, FONTS, INK

def episodes(trained):
    a=np.load(OUT/f'replay-1_{trained}.npy',mmap_mode='r')
    y=a[:,0,40,18]
    starts=np.where((y>0)&(np.roll(y,1)==0))[0]
    assert len(starts)==4
    return np.split(a,starts[1:])


def replay():
    frames=[]
    for j,(trained,blank) in enumerate(zip(episodes(True),episodes(False))):
        for i in range(0,90,3):
            img,draw=base('Four more strikes at A alone',f'Strike {j+1} of 4',
                          ['Flame · trained sheet','q change · trained','q change · blank start'])
            place(img,xs[0],68,panel(trained[i,0]))
            for x,a in zip(xs[1:],(trained,blank)):
                place(img,x,68,mapped((.30-a[i,1])/.08,blue))
            draw.text((14,321),'Fast rule   ·   dark 0 to bright 0.08 below initial q      /      Full recovery omitted',INK,FONTS[14])
            frames.append(img.quantize(80,dither=2))
    save(frames,'reinforce.gif',90)


def angles():
    data=[np.load(OUT/f'{n}.npy',mmap_mode='r') for n in ('A','north','northwest')]
    frames=[]
    for i in range(0,84,2):
        img,draw=base('Would a different source write here?',f'{(i+1)*.08:.2f} s',
                      ['From A','From the north','From the northwest'],622)
        for x,a in zip(xs,data):
            img.paste(panel(a[i,0]),(x,68))
            change=np.minimum(a[i,1]-.22,.01*np.maximum(0,a[i,2]-4.5))
            img.paste(mapped(change/.015,blue),(x,348))
        draw.text((14,319),'Potential decrease in q   ·   computed by observer, with writing disabled',INK,FONTS[14])
        draw.text((14,597),'Top: live flame      /      Bottom: single-pass estimate, dark 0 to bright 0.015 or more',INK,FONTS[14])
        frames.append(img.quantize(80,dither=2))
    save(frames,'directions.gif',120)


if __name__ == '__main__':
    replay()
    angles()
