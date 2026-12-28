"""Write the two paired movies from the exploratory run. No interpolation in time."""
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFont
from matplotlib import font_manager
from study import measure

ROOT = Path(__file__).parent
INK = '#142d40'
FONTS = {n: ImageFont.truetype(font_manager.findfont(
    font_manager.FontProperties(family='DejaVu Sans', weight='bold')), n)
    for n in (14, 16, 20)}
COLOURS = np.array([[10,24,41], [30,84,135], [64,175,205], [255,213,94], [255,252,221]])


def panel(a):
    t = np.linspace(0, .45, len(COLOURS))
    rgb = np.stack([np.interp(a, t, c) for c in COLOURS.T], axis=2)
    return Image.fromarray(rgb.astype('uint8')).resize((243,243), Image.Resampling.NEAREST)


def movie(trials, name):
    disc = name == 'disc'
    frames = []
    for i, (left, right) in enumerate(zip(trials['left']['frames'], trials[name]['frames'])):
        img = Image.new('RGB', (528, 350), '#f2f5f6')
        draw = ImageDraw.Draw(img)
        draw.text((14,9), 'A slower disc' if disc else 'Head-on collision', INK, FONTS[20])
        draw.text((512,10), f'{(i+1)*.08:.2f} s', INK, FONTS[16], anchor='ra')
        for x, title, field in [(14, 'Uniform · left strike', left),
                                (271, 'Disc · left strike' if disc else 'Uniform · both sides', right)]:
            draw.text((x,43), title, INK, FONTS[16])
            img.paste(panel(field), (x,69))
        if disc:
            draw.ellipse((347,145,437,235),outline='white',width=1)
        draw.text((14,321), 'Flame   ·   dark = off, pale = hot' +
                  ('   ·   ring = imposed disc' if disc else ''), INK, FONTS[14])
        frames.append(img.quantize(64, dither=Image.Dither.NONE))
    times = [80]*len(frames)
    times[-1] = 480
    frames[0].save(ROOT / (name+'.gif'), save_all=True, append_images=frames[1:],
                   duration=times, loop=0, optimize=True)


if __name__ == '__main__':
    _, trials = measure(11, .005, record=True)
    for name in ('disc', 'both'):
        movie(trials, name)
