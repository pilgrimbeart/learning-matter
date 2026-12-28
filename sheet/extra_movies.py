"""Render launch and collision observations on the same spatial scale."""
from PIL import Image, ImageDraw
import numpy as np
from launch import launch
from render import ROOT, INK, FONTS, panel
from medium import Sheet


def light_map(two_sides):
    s = Sheet()
    s.flame[:,4] = .12
    if two_sides:
        s.flame[:,76] = .12
    samples = np.zeros_like(s.q)
    frames = []
    for i in range(1,1601):
        below = s.flame < s.q
        _, light = s.step()
        event = below & (s.flame >= s.q) & (samples == 0)
        samples[event] = light[event]
        if i % 16 == 0:
            frames.append(samples.copy() * (.45 / 7.5))
    return frames


def save(name, title, caption, panels):
    frames = []
    for i, pair in enumerate(zip(*[frames for _, frames in panels])):
        img = Image.new('RGB', (528,350), '#f2f5f6')
        draw = ImageDraw.Draw(img)
        draw.text((14,9), title, INK, FONTS[20])
        draw.text((512,10), f'{(i+1)*.08:.2f} s', INK, FONTS[16], anchor='ra')
        for x, (label, _), field in zip((14,271), panels, pair):
            draw.text((x,43), label, INK, FONTS[16])
            img.paste(panel(field), (x,69))
            if name == 'launch':
                for col in (20,44,68):
                    u = x + col*3 + 1
                    draw.line((u,69,u,78),fill='white',width=2)
                    draw.line((u,302,u,311),fill='white',width=2)
        draw.text((14,321), caption, INK, FONTS[14])
        frames.append(img.quantize(64, dither=Image.Dither.NONE))
    times = [80]*len(frames)
    times[-1] = 900
    frames[0].save(ROOT / (name+'.gif'),save_all=True,append_images=frames[1:],
                   duration=times,loop=0,optimize=True)


if __name__ == '__main__':
    save('sample', 'Light received as flame reaches q',
         'Observer holds each reading  ·  dark 0 to pale 7.5',
         [('One front',light_map(False)),('Two fronts',light_map(True))])
    save('launch', 'Does a stronger launch stay faster?',
         'Flame  ·  white ticks mark columns 20, 44 and 68',
         [(f'Initial flame {v:.2f}',launch(11,.005,v,True)[1]) for v in (.12,.36)])
