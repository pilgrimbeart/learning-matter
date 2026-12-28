import csv
from collections import Counter


def label(axis,a):
    return 'blank' if axis<0 else ('along' if (axis-a)%180==0 else 'across')


def summary(path):
    counts=Counter()
    for row in csv.DictReader(open(path)):
        name=label(int(row['axis']),int(row['probe']))
        key=(row['width'],name)
        counts[key]+=bool(row['arrival'])
        counts[key+('total',)]+=1
    for k in sorted(counts):
        if len(k)==2:
            print(*k,counts[k],counts[k+('total',)])


if __name__ == '__main__':
    summary('relay.csv')
