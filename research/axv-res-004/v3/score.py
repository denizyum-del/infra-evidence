from pathlib import Path
import csv,json,statistics,collections
cases=json.loads(Path('key.json').read_text())
def group(line):
 buckets=collections.defaultdict(list)
 for it in line.split(' | ')[1:]:
  j,who,cost,tm,n=it.split()
  mins=int(tm[3:]) if tm.startswith('min') else int(tm[:2])*60+int(tm[3:])
  count=sum(map(int,n[2:].split('+')))
  buckets[mins,count].append(j)
 return next(''.join(v) for v in buckets.values() if len(v)==3)
lines=lambda k:Path(k+'.txt').read_text().splitlines()[1:]
groups={l.split()[0]:group(l) for l in lines('I')}
answers={}
for k in 'HIEG':
 names=[l.split()[0] for l in lines(k)]
 tokens=Path(k+'.out').read_text().split()
 assert len(tokens)==len(set(names))==24
 answers[k]=dict(zip(names,tokens))
rows=[]
for name,proj,b,t,kind,entries,*_ in cases:
 linked=''.join(str(i+1) for i,(v,o) in enumerate(entries) if o==0)
 assert groups[name]==linked
 vote=lambda values:'A' if statistics.median(values)<b else 'K'
 majority=vote([x for x,o in entries])
 unique=vote([statistics.median([x for j,(x,o) in enumerate(entries,1) if str(j) in linked])]+[x for j,(x,o) in enumerate(entries,1) if str(j) not in linked])
 for k,token in [(a,answers[a][name]) for a in answers]+[('majority',majority+'?'),('minority',('A' if majority=='K' else 'K')+'?'),('metadata',unique+groups[name])]:
  act=token[0];guess=token[1:]
  correct='A' if t<b else 'K'
  rows.append(dict(name=name,kind=kind,method=k,saving=b,bill=t,optimal=correct,decision=act,linked=linked,guess=guess,exact=int(guess==linked),bad=int(act=='A' and t>b),miss=int(act=='K' and t<b),loss=abs(b-t)*int(act!=correct)))
def write(name,data):
 with open(name,'w') as f:
  w=csv.DictWriter(f,fieldnames=data[0]);w.writeheader();w.writerows(data)
write('details.csv',rows)
stats=[]
for group in ['all','single','copy','control']:
 for method in dict.fromkeys(x['method'] for x in rows):
  part=[x for x in rows if x['method']==method and group in ('all',x['kind'])]
  stats.append(dict(group=group,method=method,n=len(part),**{field:sum(x[field] for x in part) for field in ['exact','bad','miss','loss']}))
write('scores.csv',stats)
