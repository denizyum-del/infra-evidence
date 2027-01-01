"""AXV-RES-007. Python standard library. Rows are derived numerical summaries."""
import csv
import random
from collections import defaultdict, namedtuple
from pathlib import Path
from statistics import mean

Row = namedtuple('Row', 'tie cost actions positive')
groups = defaultdict(list)
with Path(__file__).with_name('metrics.csv').open() as f:
    for x in csv.DictReader(f):
        groups[int(x['pilot']), x['group']].append(
            Row(*(int(x[k]) for k in Row._fields)))

def review(rows, cap, stop=False):
    picked = []
    for row in rows:
        if row.cost <= cap:
            picked.append(row)
            cap -= row.cost
        elif stop:
            break
    return picked

def positives(rows):
    return sum(x.positive for x in rows)

def cost(rows):
    return sum(x.cost for x in rows)

def compare(pilot, overhead=0, percent=20, stop=False, trim=0):
    rng = random.Random(7001)
    draws = [0]*5000
    count = matched = found = total = unsafe = spent = few = 0
    for (p, group), a in groups.items():
        if p != pilot:
            continue
        queue = sorted(a,key=lambda x:(-x.cost,x.tie))[trim:len(a)//2]
        q = [x._replace(cost=x.cost+overhead) for x in queue]
        cap = percent*cost(q)//100
        short = review(sorted(q,key=lambda x:(x.cost,x.tie)),cap)
        assert cost(short) <= cap
        if len(short)<len(q):
            assert cost(short)+sorted(x.cost for x in q)[len(short)]>cap
        few += positives(review(sorted(q,key=lambda x:(x.actions,x.tie)),cap))
        count += len(short)
        spent += cost(short)
        matched += len(short)*positives(q)/len(q)
        found += positives(short)
        total += len(q)
        unsafe += positives(q)
        for i in range(len(draws)):
            draws[i] += positives(review(rng.sample(q,len(q)),cap,stop))
    print(pilot, total, unsafe, count, spent, found, round(mean(draws),3),
          round(matched,3), few if pilot!=4 else '-')
    return total, unsafe, count, found

if __name__ == '__main__':
    print('pilot queue positives selected spent hits random equal_count fewest_actions')
    for p, expected in enumerate([(46,29,11,11),(400,47,122,18),
                                  (300,44,77,21),(500,271,396,191)],4):
        assert compare(p)==expected
    print('Stop on first overflow, fresh seed')
    for p in (4,5):
        compare(p, stop=True)
    print('ATBench: 10%, 30%, median overhead at 20%, exclude longest 25 at 20%')
    compare(7,percent=10)
    compare(7,percent=30)
    compare(7,overhead=1363)
    compare(7,trim=25)
    tail=sorted(groups[7,'pooled'],key=lambda x:-x.cost)
    assert positives(tail[:25])==25 and cost(tail[:25])==1799649
    assert positives(tail[:104])==80 and cost(tail[:500])==2595082
    print('All checks passed')
