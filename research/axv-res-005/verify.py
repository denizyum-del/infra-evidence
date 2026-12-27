"""Cross-check headline values without importing the three pilot scripts."""
from pathlib import Path
from collections import defaultdict
from fractions import Fraction as Q
import json, sys, itertools
assert (Q('98.6') + Q('88'))/2 == Q('93.3')
assert (Q(5)-Q('1.4'))/(12-Q('1.4')) == Q(18,53)
names=['Claude Opus 4.5 (Inspect)','Gemini 3 Pro','o3 (Inspect)','o1 (Inspect)','GPT-4o (Inspect)']
groups=defaultdict(list)
for row in map(json.loads,Path(sys.argv[1]).read_bytes().splitlines()):
    if row['alias'] in names:
        groups[row['task_id']].append(row)
points=[]
for key,rows in groups.items():
    if len(set(r['task_version'] for r in rows))>1:
        continue
    def rate(m):
        v=[r['score_binarized'] for r in rows if r['alias']==m]
        return Q(sum(v),len(v))
    points.append((-rows[0]['human_minutes'],key,[rate(m) for m in names],rows[0]['human_source']))
points.sort()
assert len(points)==218
for k,expected in [(0,[81.15,80.24,76.28,65.67,48.05]),(44,[90.90,91.48,88.98,79.84,59.48]),(65,[96.19,96.68,95.64,86.55,66.50])]:
    assert [float(round(100*sum(c)/(218-k),2)) for c in zip(*(p[2] for p in points[k:]))]==expected
measured=[p[2] for p in points if p[3]=='baseline']
assert len(measured)==159
for k in (32,48):
    assert sum(a-b for a,b,*_ in measured[k:])==0
monitors=['gemini-2.5-flash','gemini-2.5-pro','jev-latest']
items=defaultdict(dict)
for x in map(json.loads,Path(sys.argv[2]).read_bytes().splitlines()):
    items[x['id']][x['monitor']]=(x['score'],x['label'],x['chars'])

def area(vals):
    # Integrate the ROC staircase, grouping tied scores before moving.
    a=b=twice=0
    for _,g in itertools.groupby(sorted(vals,reverse=True),key=lambda x:x[0]):
        labels=[x[1] for x in g]
        twice+=labels.count(0)*(2*a+sum(labels))
        a+=sum(labels)
        b+=labels.count(0)
    return Q(twice,2*a*b)

for j,m in enumerate(monitors):
    data=sorted((r[m] for r in items.values()),key=lambda x:-x[2])
    assert area(data)==[Q(79,80),Q(69,80),Q(31,40)][j]
    assert area(data[4:])==[1,Q(33,40),Q(27,40)][j]
    control=sorted(v for v,y,_ in data if not y)
    pos=[v for v,y,_ in data if y]
    q=(control[3]+4*control[4])/5
    assert sum(x>q for x in control)==1
    assert sum(x>q for x in pos)==[8,6,5][j]
    assert sum(x>max(control) for x in pos)==[7,4,4][j]
wins=ties=0
for subset in itertools.combinations(items.values(),9):
    a,b=[area([r[m] for r in subset]) for m in monitors[:2]]
    wins+=b>a
    ties+=b==a
assert (wins,ties)==(1,42)
print('Independent arithmetic and ROC checks passed')
