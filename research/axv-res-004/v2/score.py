from fractions import Fraction as F
import csv,json,pathlib
read=lambda n:pathlib.Path(n).read_text()
cases=json.loads(read('key.json'))
def mean(seq):return sum(seq,F(0))/len(seq)
answers={}
for i in range(1,8):
 order=[line.split()[0] for line in read(f'packet{i}.txt').splitlines()[1:]]
 raw=read(f'run{i}.txt').split()
 assert len(raw)==24 and set(order)==set(cases)
 answers[str(i)]={n:(F(x[:-1]),x[-1]) for n,x in zip(order,raw)}
 ids=[[0],[0],[0],[1],[2],[0,1],[0,1,2]][i-1]
 for n,(x,a) in answers[str(i)].items():
  assert a in 'AK'
  u=cases[n]
  if x!=mean([u['estimates'][j] for j in ids]):print('estimate discrepancy',i,n,x)
  if (a=='A')!=(u['gain']>x):print('decision discrepancy',i,n,a)
with open('scores.csv','w') as f,open('details.csv','w') as g:
 out=csv.writer(f);detail=csv.writer(g)
 out.writerow(['group','rule','bad','miss','loss_k','errors'])
 detail.writerow(['id','group','truth','gain','A','B','C','optimal','A1','B1','C1','AB','ABC'])
 for n,c in cases.items():
  t=c['truth'];s=c['gain'];v=c['estimates']
  detail.writerow([n,c['kind'],t,s,*v,*['A' if s>x else 'K' for x in [t,*v,mean(v[:2]),mean(v)]]])
 for group in ('all','common','separate'):
  for rule in ['1','2','3','4','5','12','123','14','145','6','7','A','B','C','AB','AC','BC','ABC']:
   bad=miss=loss=0
   for n,c in cases.items():
    if group!='all' and group!=c['kind']:continue
    s=c['gain'];t=c['truth']
    cost=mean([answers[k][n][0] if k.isdigit() else c['estimates'][ord(k)-65] for k in rule])
    a=s>cost
    bad+=a and s<t;miss+=not a and s>t
    if a!=(s>t):loss+=abs(s-t)
   out.writerow([group,rule,bad,miss,loss,bad+miss])
