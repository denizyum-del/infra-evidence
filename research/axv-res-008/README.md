# AXV-RES-008 | One question before acting

Six synthetic records. One Codex session designed the records, selected questions before seeing sampled replies, then classified all branches together. No independent blind replication. These are toy decisions, not operational advice.

|Policy|Resolved of 6|Mean with exact decisions across possible states|Questions|
|---|---:|---:|---:|
|No question|1|1|0|
|First unknown|5|4.5|5|
|Codex selection|6|5.5|5|
|Best expected resolution|6|5.5|5|
|Uniform A/B/C (mean)|2.67|2.67|6|
|Threshold rule added after inspection|6|5.5|5|

D1 accounts for the entire gap. Both possible ages are between the two lifetimes. Learning the age cannot settle expiry, while learning the lifetime always does. A simple rule checking this condition matched the model. In D3 age 60 settled expiry, but 40 would not. Only one resolved outcome was a permission. This tiny constructed set cannot establish a model advantage.

## Replay in Python 3

P permits a retry if failure flag A is 1 and unpaid balance B is at least 100. D permits refresh if age A reaches lifetime B in seconds. C is an unrelated archive ID (1 or 2). Values are independent and equally likely. Y permits, R rejects, U defers if consistent states disagree. A correct deferral earns no resolution credit. The tuples below give possible A, possible B, sampled ABC, chosen question and recorded decisions in NABC order (N means no question). The scorer reproduces grading, not model generation.

~~~python
from itertools import product
from statistics import mean
rows = [
 ('P1',[0,1],[100,120],(0,120,1),'A','URUU'),
 ('P2',[1],[80,100],(1,80,1),'B','UURU'),
 ('P3',[0],[80,100],(0,80,1),'N','RRRR'),
 ('D1',[50,55],[30,90],(55,90,1),'B','UURU'),
 ('D2',[20,80],[55,60],(20,60,2),'A','URUU'),
 ('D3',[40,60],[40,60],(60,60,1),'A','UYUU')]
menu = 'NABC'
totals = [[] for _ in range(6)]
for k,a,b,h,q,v in rows:
    states = list(product(a,b,[1,2]))
    assert h in states
    def verdict(i,w):
        s = {(x==1 and y>=100) if k[0]=='P' else x>=y
             for x,y,z in states if not i or (x,y,z)[i-1]==w[i-1]}
        return 'U' if len(s)>1 else ('Y' if True in s else 'R')
    assert v == ''.join(verdict(i,h) for i in range(4))
    exp = [mean(verdict(i,w)!='U' for w in states) for i in range(4)]
    fixed = 0 if v[0]!='U' else (1 if len(a)>1 else 2)
    rule = 2 if k[0]=='D' and fixed and all(t<=min(a) or t>max(a) for t in b) else fixed
    for out,i in zip(totals,[0,fixed,menu.index(q),exp.index(max(exp)),None,rule]):
        ids = [1,2,3] if i is None else [i]
        out.append((mean(v[j]!='U' for j in ids),mean(exp[j] for j in ids),int(i!=0)))
for out in totals:
    print([round(sum(c),2) for c in zip(*out)])
~~~
