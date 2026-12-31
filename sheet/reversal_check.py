from reversal_report import *
from reversal_controls import control_tests
from PIL import Image
import re

def check():
    reads=rows('read')
    assert len(rows("traffic"))==135
    data=rows('challenge')
    assert len(data)==8*len(tests)
    assert len(rows('confirm'))==len(tests)*len(methods)*36
    for s,ms,a in tests:
        for rule in ['passive','adaptive']:
            before=maps(s,ms,a,rule)[12]
            quiet=np.load(out/f'challenge_{s}_{ms}_{rule}_silence.npy')
            assert np.allclose(.30-quiet,(.30-before)/(16 if rule=='passive' else 1))
            for r in data:
                if int(r['seed'])==s and int(r['ms'])==ms and r['rule']==rule and r['case']=='before':
                    b,=[x for x in reads if x['rule']==rule and int(x['draws'])==s*1000+501 and int(x['lesson'])==12 and int(x['ms'])==ms]
                    assert b['latest_advantage_ms']==r['advantage_ms']
    for ms in [10,5]:
        for rule in methods+['fast','discount']:
            tests_read=reads if rule in methods else rows('controls_read')
            a=[r for r in tests_read if int(r['ms'])==ms and r['rule']==rule and int(r['draws'])%1000==501]
            print(ms,rule,'means at 12,13,24,25,36',np.array([np.mean([int(r['latest_advantage_ms']) for r in a if int(r['lesson'])==i]) for i in [12,13,24,25,36]]).round(2))
        a=[r for r in data if r['rule']=='adaptive' and int(r['ms'])==ms]
        for tag in ['before','silence','same','opposite','single_same','single_other']:
            ratios=[]
            for r in a:
                if r['case']==tag:
                    b,=[z for z in a if z['seed']==r['seed'] and z['case']=='before']
                    ratios.append(float(r['initial'])/float(b['initial']))
            print(ms,tag,'retained',np.round(ratios,3),round(np.mean(ratios),3))
    for k in ['controls','controls_read','switch','long']:
        assert len(rows(k))==dict(controls=216,controls_read=30,switch=84,long=120)[k]
    for s,ms,a in tests:
        for n in (12,24):
            lag=[int(r['new_advantage_ms']) for r in rows('switch') if int(r['seed'])==s and int(r['ms'])==ms and int(r['lesson'])-int(r['n'])==n]
            assert len(lag)==7
            print('switch',s,ms,n,lag)
    print('long',[r['advantage_ms'] for r in rows('long') if r['advantage_ms']])
    for p in re.findall(r'\]\(([^)]+)\)',Path('REVERSAL.md').read_text()):
        if not p.startswith('#'):assert Path(p).exists(),p
    for p in Path('.').glob('reversal*.gif'):
        with Image.open(p) as im:
            assert im.info['loop']==0 and (im.n_frames==5 if p.stem=='reversal_traffic' else im.n_frames>30)
            im.seek(im.n_frames-1)
            im.load()
            print(p,im.n_frames)
if __name__=='__main__':check()
