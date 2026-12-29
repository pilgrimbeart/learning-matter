"""Show the collisions that precede the central probe."""
from pair_movies import out,np,Image,ImageDraw,navy,white,marker,board,text,write
from pairs import pairs

frames=[]
times=[]
names=['rows','columns','diagonals']
for j in range(4):
    a=[np.load(out/f'{name}_{j}.npy') for name in names]
    for i in range(1,70,2):
        pic=Image.new('RGB',(636,336),white)
        d=ImageDraw.Draw(pic)
        text(d,12,20,'Which corners fire together?',19,anchor='lm')
        text(d,624,20,f'Turn {j+1} of 4    /    {(i+1)/10:.1f} s',14,anchor='rm')
        for k,name in enumerate(names):
            letters=pairs[name][j%2]
            x=12+208*k
            text(d,x+98,55,name.title()+'   '+ ' + '.join(letters),14)
            pic.paste(board(a[k][min(i,len(a[k])-1)]),(x,76))
            for p in 'ABCD':
                marker(d,x,76,p,source=p in letters)
        text(d,318,292,'Squares = taps     /     Gold = flame     /     Blue = change in q',13)
        text(d,318,315,'Each turn starts after full recovery. Only q carries over.',13)
        frames.append(pic.quantize(112))
        times.append(60 if i!=69 else 550)
write('pair_training',frames,times)
