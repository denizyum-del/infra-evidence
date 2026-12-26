"""Finite witness enumeration for Bounds 15. Run after collecting predictions."""
import itertools as it
import json
from pathlib import Path
import sys

def oracle():
    out = {}
    def record(values, predicate):
        vals = set(values)
        truth = {predicate(x) for x in vals}
        out[f'B{len(out)+1:02}'] = [min(vals), max(vals), 'U' if len(truth)>1 else 'Y' if True in truth else 'N']
    record((x for x in range(32) if x-14 >= 4 and 36-x == x-14+8),lambda x:x>=22)
    record((s+45 for s in range(97,107) for d in range(-3,5)
            if s+45-(133-d)==14 and s+45-(142-d)==5),lambda x:x<145)
    record((e for a,b,c,d,e in it.permutations(range(1,6))
            if a<c and b==d+2 and a<e<b and (c<=3)!=(d<=3)),lambda x:x<=3)
    record((67-s2 for s2 in range(68) for f3 in range(6,20)
            if (67-s2)+2*s2+12+2*(19-f3)+3*f3==127),lambda x:x>63)
    # A has 57 or 58 values <=499, two >500. Across both routes at
    # most 94 are <500 and exactly 96 <=500. Values <500 may all equal 499.
    record((38-b for a in (57,58) for b in range(39) if a+b<95),lambda x:x>=1)
    record((len(set(range(a,a+37))|set(range(b,b+49))) for a in range(11,22)
            for b in range(35,55) if 49<a+37<=54 and b<=49<b+49),lambda x:x<=85)
    # Multiplicity 1/2/3 bins. Pair-only cells = each intersection minus z.
    record((x for z in range(8) for y in range(41) for x in range(41)
            if x+2*y+3*z==60 and x+y+z==40 and y+3*z==24),lambda x:x<28)
    record((sum(32+d1<=t<45+d2 for t in range(20,61))
            for d1,d2 in it.product(range(4,10),repeat=2) if 32+d1<=39),lambda x:x>=13)
    record((1+7+5+j for j in range(8)),lambda x:x<=12)
    record((c for a,b,c in it.product(range(5,18),repeat=3)
            if a+b+c==27 and b<=9 and 30*a+45*b+60*c==1170),lambda x:x>=9)
    record((a for a,c in it.product(range(26),repeat=2)
            if a+3*c+3==25 and a+7*c+12==46),lambda x:x>13)
    record((v for n in range(33,39) for v in [2004000-32000*n+60000] if v%16000==0),lambda x:x>900000)
    record((d for d in range(3,7) if 5<=17-d<=13 and 6<=4+d<=10),lambda x:x>=5)
    record((y for y in range(19) if 18-y+2*y+18==44),lambda x:x<=7)
    record((x for x in range(16) if (21-x)*30 >= (5+x)*50),lambda x:x<=4)
    return out


def score(p):
    gold = oracle()
    if type(p)!=dict or set(p)!=set(gold):
        raise ValueError('Expected B01 to B15')
    for v in p.values():
        if type(v)!=list or len(v)!=3 or any(type(i)!=int for i in v[:2]) or v[0]>v[1] or v[2] not in ('Y','N','U'):
            raise ValueError('Expected ordered integer bounds and verdict')
    return {name:[k for k in gold if p[k][sl]!=gold[k][sl]]
            for name,sl in [('range_errors',slice(0,2)),('verdict_errors',2),('case_errors',slice(None))]}


def unique(items):
    if len(dict(items))!=len(items):
        raise ValueError('Duplicate key')
    return dict(items)


if __name__=='__main__':
    print(json.dumps(oracle() if len(sys.argv)==1 else score(json.loads(
        Path(sys.argv[1]).read_text(),object_pairs_hook=unique)),indent=2))
