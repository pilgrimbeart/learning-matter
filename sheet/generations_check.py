"""Cross-check masks, frozen results and camera frames."""
from generations_report import *
from generations_return import cuts
from PIL import Image
import re

def check():
    r=fetch('_return')
    reads=fetch('_read')
    assert len(r)==60 and len(fetch('_space'))==156
    for tag in cases[-2:]+extra:
        mask,used,arms=cuts(tag)
        assert np.array_equal(np.where(mask,arms['original'],arms['elsewhere']),arms['full'])
        assert ((arms['elsewhere']<.30).any(axis=0)).sum()==((arms['random']<.30).any(axis=0)).sum()
        def match(a):
            return tuple(int(a[k]) for k in ('seed','ms','waves'))==tag
        rows=[a for a in r if match(a)]
        baseline=[a for a in reads if match(a) and a['generation']=='2']
        for a in rows:
            if a['variant']=='full':
                b,=[v for v in baseline if v['draws']==a['draws']]
                for k in ('collision_ms','blank_ms','saved_ms'):assert a[k]==b[k]
        print(tag,[(name,round(np.mean([int(a['saved_ms']) for a in rows if a['variant']==name]),1)) for name in arms])
    for p in re.findall(r'\]\(([^)]+)\)',Path('GENERATIONS.md').read_text()):
        if not p.startswith('#'):assert Path(p).exists(),p
    for gif in Path('.').glob('generations*.gif'):
        with Image.open(gif) as a:
            assert a.info['loop']==0 and a.n_frames>=6
            a.seek(a.n_frames-1)
            a.load()
            print(gif,a.n_frames)
if __name__=='__main__':check()
