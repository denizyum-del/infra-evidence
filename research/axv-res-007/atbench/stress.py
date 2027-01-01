exec(open('test7.py').read().split("print(stats(D)")[0])
from itertools import accumulate
from bisect import bisect_right
print('largest5',stats(q[:5]),'top25',stats(q[:25]),'remainder',stats(q[25:]))
a=sorted(q,key=lambda v:v[1])
j=bisect_right(list(accumulate(x[1] for x in a)),sum(x[1] for x in a)//5)
assert j==396 and sum(x[3] for x in a[:j])==191
print('remaining',stats(a[j:]))
for cut in (5,25,50):trial(q[cut:],n=1000)
for b,h in [(10,0),(20,0),(20,1363)]:
 cap=sum(x[1]+h for x in q)*b//100
 def test(z):
  t=cap;v=0
  for x in z:
   if x[1]+h<=t:v+=x[3];t-=x[1]+h
  return v
 v=[test(sorted(rng.sample(q,len(q)),key=lambda x:x[2])) for _ in range(500)]
 print('action tie',b,h,st.mean(v),min(v),max(v))
