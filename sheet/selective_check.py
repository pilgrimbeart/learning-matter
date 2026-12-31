from selective_report import *
from PIL import Image
import re
def check():
    assert len(rows('selective_reads'))==138
    assert len(rows('selective_summary'))==46
    assert len(rows('selective_live'))==144
    assert len(rows('selective_cuts'))==24
    assert len(rows('selective_flat_read'))==24
    for t in fresh:
        seed,ms,first=t
        for kind,delay,n in main:
            m=load(t,'gentle',kind,delay)
            assert m.shape==(n+1,41,41) and m.min()>=.22-1.e-14 and m.max()<=.30
            for r in lookup(rows('selective_reads'),t,'gentle',kind,delay,n):
                assert (int(r['lead'])<0 if kind=='pair' else int(r['lead'])>0)
        for k in ['pair','alternating']:
            r,=[r for r in lookup(rows('selective_cuts'),t,'gentle',k,0,12) if r['mode']=='exchange']
            assert int(r['lead'])*(1 if k=='pair' else -1)>0
    for r in rows('selective_reads')+rows('selective_flat_read'):
        assert int(r['new_ms'])-int(r['old_ms'])==int(r['lead'])
    for k in ['pair','alternating']:
        for t in controls:
            rr=lookup(rows('selective_flat_read'),t,'flat',k,0,12)
            print(k,t,[int(r['lead']) for r in rr])
            assert len(rr)==3
    for p in re.findall(r'\]\(([^)]+)\)',Path('SELECTIVE.md').read_text()):
        if not p.startswith('#'):assert Path(p).exists(),p
    for p in [Path('evidence.gif'),*Path('.').glob('selective*.gif')]:
        with Image.open(p) as a:
            assert a.info['loop']==0 and a.n_frames>=10
            a.seek(a.n_frames-1)
            a.load()
            print(p,a.n_frames)
if __name__=='__main__':check()
