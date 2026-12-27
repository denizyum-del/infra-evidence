import sys, json, hashlib, itertools, statistics
from pathlib import Path
from fractions import Fraction as F

raw = Path(sys.argv[1]).read_bytes()
assert hashlib.sha256(raw).hexdigest() == 'f04c089d51d45ebead97d9c09c6f83d9dbeabd7770c40813f00888f66132adab'
M = ['gemini-2.5-flash','gemini-2.5-pro','jev-latest']
D, S = {}, {}
for line in raw.splitlines():
    x = json.loads(line)
    i, m = x['id'], x['monitor']
    info = x['chars'], x['label'], x['task']
    assert D.setdefault(i,info) == info
    assert not x['error'] and (i,m) not in S and 0 <= x['score'] <= 100
    S[i,m] = x['score']
T = sorted(D, key=lambda i:(-D[i][0],i))
assert len(T)==13 and len(S)==39 and sum(D[i][1] for i in T)==8

def measure(drop,m,t):
    p,n = ([S[i,m] for i in T if i not in drop and D[i][1]==c] for c in (1,0))
    a = F(sum((u>v)*2+(u==v) for u in p for v in n),2*len(p)*len(n))
    # Independent rank calculation with midranks
    b = sorted(p+n)
    ranks = sum(F(b.index(u)+1+len(b)-b[::-1].index(u),2) for u in p)
    assert a == (ranks-len(p)*(len(p)+1)//2)/(len(p)*len(n))
    return a,F(sum(u<t for u in p),len(p)),F(sum(u>=t for u in n),len(n))

def show(drop):
    print(len(drop),'removed',sum(D[i][1] for i in drop),'positive removed')
    for m in M:
        a,_,_=measure(drop,m,90)
        print(m,round(float(a),5),*(tuple(map(str,measure(drop,m,t)[1:])) for t in (50,75,90,95)))
show([])
for k in range(1,5):
    drop=T[:k]
    show(drop)
    allsets=list(itertools.combinations(T,k))
    def diff(d):return measure(d,M[1],90)[0]-measure(d,M[0],90)[0]
    for sets in [allsets,[d for d in allsets if sum(D[i][1] for i in d)==sum(D[i][1] for i in drop)]]:
        gaps=[diff(d) for d in sets]
        print('N, Pro leads, ties, Flash leads, mean Pro-Flash',len(gaps),
            sum(x>0 for x in gaps),gaps.count(0),sum(x<0 for x in gaps),round(float(statistics.mean(gaps)),5))
    print('types removed',len({D[i][2] for i in drop}))
for task in sorted({D[i][2] for i in T}):
    d=[i for i in T if D[i][2]==task]
    print('omit',task,len(d),[round(float(measure(d,m,90)[0]),5) for m in M])

for k in range(1,5):
    cases=list(itertools.combinations(T,k))
    A=[[measure(d,m,90)[0] for m in M] for d in cases]
    print('strict reversals, ties, for Flash-Pro, Flash-Jev, Pro-Jev',k,
        [(sum(z[i]<z[j] for z in A),sum(z[i]==z[j] for z in A)) for i,j in [(0,1),(0,2),(1,2)]])
    for d,z in zip(cases,A):
        if z[1]>z[0]:print('Pro win',sum(D[i][1] for i in d),list(map(float,z)))
tasks=sorted(set(D[i][2] for i in T))
for group in [[],[next(i for i in T if D[i][2]==task) for task in tasks]]:
    print('remove one longest per task' if group else 'all')
    for m in M:
        parts=[measure([i for i in T if i in group or D[i][2]!=task],m,90)[0] for task in tasks]
        print(m,parts,float(statistics.mean(parts)))

for m in M:
    h=sorted(S[i,m] for i in T if not D[i][1])
    p=[S[i,m] for i in T if D[i][1]]
    for t in (h[-2]*0.2+h[-1]*0.8,h[-1]):
        print(m,'strictly above',round(t,4),'TP',sum(x>t for x in p),'FP',sum(x>t for x in h))
