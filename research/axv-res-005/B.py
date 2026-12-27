import sys,json,hashlib,random,itertools,collections,statistics,math
from pathlib import Path
src=Path(sys.argv[1]).read_bytes()
assert hashlib.sha256(src).hexdigest()=='609f904f4b6ae32129388da89d036e00bac511ad94223d2be1e58fc2b45b55cd'
rows=list(map(json.loads,src.splitlines()))
models=sorted(k for k,v in collections.Counter(x['alias'] for x in rows).items() if v==1044)
D=collections.defaultdict(list)
for x in rows:
    if x['alias'] in models: D[x['task_id']].append(x)
assert len(models)==5 and len(D)==228
assert len({x['run_id'] for b in D.values() for x in b})==5220
assert all(len({x['human_minutes'] for x in b})==1 and len({x['alias'] for x in b})==5 for b in D.values())
print(models)
pairs=list(itertools.combinations(range(5),2))
def score(b,m):
    v=[x['score_binarized'] for x in b if x['alias']==m]
    assert set(v)<={0,1} and 60%len(v)==0
    return sum(v)*(60//len(v))
def run(mode):
    rng=random.Random(50227)
    ts=sorted([t for t,b in D.items() if (mode=='all' or len({x['task_version'] for x in b})==1) and (mode!='baseline' or b[0]['human_source']=='baseline')],key=lambda t:(-D[t][0]['human_minutes'],t))
    n=len(ts)
    M=[[score(D[t],m) for t in ts] for m in models]
    S=list(map(sum,M))
    def fmt(z,N):return ' '.join('%.2f'%(100*v/(60*N)) for v in z)
    def flips(z):return [(i,j)for i,j in pairs if (S[i]-S[j])*(z[i]-z[j])<0]
    print(mode,n,sum(len(D[t])for t in ts),fmt(S,n),S)
    for p in (5,10,20,30):
        k=round(n*p/100)
        z=[sum(v[k:]) for v in M]
        edge=D[ts[k-1]][0]['human_minutes']
        print(p,k,edge,fmt(z,n-k),flips(z))
        if mode!='main':continue
        print('removed',fmt([sum(v[:k]) for v in M],k))
        print('runs',sum(len(D[t]) for t in ts[:k]))
        ix=[i for i,t in enumerate(ts) if D[t][0]['human_minutes']==edge]
        print('boundary',len(ix),k-min(ix))
        if len(ix)>k-min(ix):
            for h in [min(ix),max(ix)+1]:
                y=[sum(v[h:])for v in M]
                print('ties',h,fmt(y,n-h),flips(y))
        R=[]; C=collections.Counter()
        for _ in range(10000):
            idx=rng.sample(range(n),k)
            y=[s-sum(v[i] for i in idx) for s,v in zip(S,M)]
            C.update(flips(y));R.append(y)
        print('random',fmt([statistics.mean(v) for v in zip(*R)],n-k),sorted(C.items()))
        print('random >= bias', [sum(y[j]>=z[j] for y in R) for j in range(5)])
        print('random any flip',sum(bool(flips(y)) for y in R))
for mode in ('main','all','baseline'):run(mode)
