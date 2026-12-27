# Exploratory mechanical replication. No additional language-model outputs.
import random,csv,statistics
def draw(seed):
 r=random.Random(seed)
 m=[s*x for s in (-1,1) for x in [3,6,9,12,16,19,23,26,31,34,40,47]]
 r.shuffle(m); tags=['common','separate']*12;r.shuffle(tags)
 result=[]
 for i,margin in enumerate(m):
  t=r.randrange(10,33)*10
  r.randrange(8,36);r.randrange(2,8)
  common=tags[i]=='common'
  shock=r.randint(-50,50) if common else 0
  v=[t+shock+r.randint(-15,15) if common else t+r.randint(-52,52) for j in range(3)]
  for lo,hi in [(3,9),(3,8),(4,17),(4,12),(6,23),(4,16)]:r.randrange(lo,hi)
  result.append((t,t+margin,v,tags[i]))
 return result
def score(d):
 def loss(rule):
  errors=[g-t for t,g,v,k in d if (g>t)!=(g*len(rule)>sum(v[j] for j in rule))]
  return sum(map(abs,errors)),sum(e<0 for e in errors)
 a,b,c,ab,ac,bc,abc=[loss(rule) for rule in [(0,),(1,),(2,),(0,1),(0,2),(1,2),(0,1,2)]]
 pairs=sum(2*z[0]<x[0]+y[0] for x,y,z in [(a,b,ab),(a,c,ac),(b,c,bc)])
 return a[0],abc[0],int(a[0]>0 and 5*abc[0]<=4*a[0] and abc[1]<=a[1] and pairs>=2)
assert score(draw(427121))==(59,53,0)
with open('stress.csv','w') as f:
 w=csv.writer(f);w.writerow(['group','n','mean_A','mean_ABC','better','equal','worse','pass_all_groups_only'])
 ds=[draw(i) for i in range(10000)]
 for group in ('all','common','separate'):
  results=[score([x for x in d if group=='all' or x[-1]==group]) for d in ds]
  a,b,p=zip(*results)
  w.writerow([group,len(ds),statistics.mean(a),statistics.mean(b),sum(x>y for x,y in zip(a,b)),sum(x==y for x,y in zip(a,b)),sum(x<y for x,y in zip(a,b)),sum(p) if group=='all' else ''])
