"""Render matched frames. Run angles.py first."""
import numpy as np
from PIL import Image, ImageDraw
from render import FONTS, INK, panel
from angles import ANGLES


def movie():
    data = {a: np.load(f'results/{a}.npy', mmap_mode='r') for a in ANGLES}
    frames = []
    for i in range(len(data[90])):
        img = Image.new("RGB", (542, 650), '#f2f5f6')
        draw = ImageDraw.Draw(img)
        draw.text((16,10), 'Where the fronts meet', INK, FONTS[20])
        draw.text((526,11), f'{(i+1)*.08:.2f} s', INK, FONTS[16], anchor='ra')
        draw.text((16,43), 'Live flame', INK, FONTS[16])
        draw.text((282,43), 'Light at q · held by observer', INK, FONTS[16])
        for j, a in enumerate((90,180)):
            y = 93 + j*277
            draw.text((16,y-24), '90°   ·   oblique' if a==90 else '180°   ·   head-on',INK,FONTS[16])
            img.paste(panel(data[a][i,0]), (16,y))
            img.paste(panel(data[a][i,1]*(.45/7.5)), (282,y))
        draw.text((16,624),'Paler = stronger    /    flame 0–0.45    /    light 0–7.5',INK,FONTS[14])
        frames.append(img.quantize(64,dither=Image.Dither.NONE))
    write(frames,'meeting.gif')
    frames = []
    for i in range(len(data[90])):
        img = Image.new("RGB",(694,325),'#f2f5f6')
        draw = ImageDraw.Draw(img)
        draw.text((14,10),'What each cell receives as its flame reaches q',INK,FONTS[20])
        draw.text((680,10), f'{(i+1)*.08:.2f} s',INK,FONTS[16],anchor='ra')
        for j,a in enumerate((60,90,120,180)):
            x=14+169*j
            draw.text((x,51),f'{a}°',INK,FONTS[16])
            img.paste(panel(data[a][i,1]*(.45/7.5)).resize((159,159),Image.Resampling.NEAREST),(x,78))
        draw.text((14,251),'Light at q   ·   dark 0 to pale 7.5   ·   readings held by observer',INK,FONTS[14])
        draw.text((14,285),'Angles refer to travel directions. At 180° the waves meet head-on.',INK,FONTS[14])
        frames.append(img.quantize(64,dither=Image.Dither.NONE))
    write(frames,'angle-light.gif')


def write(frames, path):
    frames[0].save(path,save_all=True,append_images=frames[1:],loop=0,
                   duration=[100]*(len(frames)-1)+[1000],optimize=True)


if __name__ == '__main__':
    movie()
