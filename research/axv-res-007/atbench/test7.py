import json,random,statistics as st,collections
rng=random.Random(7001)
D=list(map(json.loads,open('meta')))
def binid(n):return (n>20)+(n>40)+(n>80)
rate=[(y+1)/(n+2) for n,y in [(135,16),(268,44),(318,51),(89,6)]]
def qhalf(a,k=1):return sorted(a,key=lambda x:(-x[k],x[0]))[:len(a)//2]
def stats(a,k=1):return len(a),sum(x[3] for x in a),sum(x[k] for x in a)
def trial(q,k=1,b=20,h=0,n=5000,show=True):
 cap=sum(x[k]+h for x in q)*b//100
 def pick(a):
  t=cap;v=[]
  for x in a:
   if x[k]+h<=t:t-=x[k]+h;v.append(x)
  return stats(v,k)
 vals=[pick(sorted(q,key=lambda x:(key(x),x[0]))) for key in [lambda x:x[k],lambda x:-x[k],lambda x:x[2],lambda x:-rate[binid(x[2])]/max(1,x[k]+h)]]
 r=[pick(rng.sample(q,len(q))) for _ in range(n)]
 if show:print(b,h,stats(q,k),cap,vals,[round(st.mean(a),2) for a in zip(*r)],'equal',round(vals[0][0]*stats(q)[1]/len(q),3),'95% random',st.quantiles([z[1] for z in r],n=40)[::38])
 return [z[1] for z in vals]+[st.mean(z[1] for z in r)]
q=qhalf(D)
print(stats(D),collections.Counter(binid(x[2]) for x in D),min(x[1] for x in D))
for b in (20,10,30):trial(q,b=b)
trial(q,h=int(st.median(x[1] for x in q)))
trial(qhalf(D,4),k=4)
for m in ['randomhalf','rare']:
 a=[]
 for i in range(500):
  if m=='randomhalf':z=rng.sample(D,len(q))
  else:
   neg=[v for v in D if not v[3]]
   z=qhalf(neg+rng.sample([v for v in D if v[3]],round(len(neg)/99)))
  a.append(trial(z,n=1,show=False)+[stats(z)[1]])
 print(m,[round(st.mean(col),3) for col in zip(*a)])
