import csv,statistics
rows=list(csv.DictReader(open('common.csv')))
assert len(rows)==486 and all(r['cells']=='1681' and r['exclusive']=='0' for r in rows)
for rad in ('8','14','18'):
    for k in ('initial','turned','pairs','apart','blank'):
        for off in range(1+(k in ('initial','pairs'))):
            part=[r for r in rows if r['condition']==k and r['radius']==rad and int(r['dx'])+int(r['dy'])==off]
            a=[float(r['lead']) for r in part]
            print(rad,k,off,len(a),round(statistics.mean(a),1),min(a),max(a),sum(x>0 for x in a),sum(int(r['strict']) for r in part))

def summary(file,key):
    from collections import Counter
    data=[r for r in csv.DictReader(open(file)) if r['success']]
    for group in sorted(set(map(key,data))):
        print(file,group,Counter(r['success'] for r in data if key(r)==group))
    return data

def group(r):
    return r['condition'],int(r['dx'])+int(r['dy'])
w=summary('common_window.csv',group)
f=summary('common_fresh.csv',group)
assert len(w)==150 and len(f)==48 and all(r['cells']=='1681' for r in f)
assert all(int(r['sample_ms'])==1250 for r in w)
with open('common_window.csv') as file:
    training=[set(map(int,r['valid_ms'].split())) for r in csv.DictReader(file) if not r['success']]
assert len(training)==18 and set.intersection(*training)==set(range(1200,1301,10))
for r in w:
    assert int(r['success'])==int('1250' in r['valid_ms'].split())
for r in f:
    target='0011' if int(r['first']) else '1100'
    assert int(r['success'])==int(''.join(r[k] for k in 'NSWE')==target)
for direction in (0,1):
    cases=[r for r in f if group(r)[1]==2 and int(r['first'])^int(int(r['dx'])>0)==direction]
    print('across' if direction else 'along',sum(int(r['success']) for r in cases),len(cases))
