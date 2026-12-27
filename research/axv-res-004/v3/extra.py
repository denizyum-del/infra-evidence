from score import *
extra=[]
for k in 'HI':
 names=[l.split()[0] for l in lines('repeat'+k)]
 tokens=Path('repeat'+k+'.out').read_text().split()
 assert len(tokens)==len(set(names))==24
 for name,y in zip(names,tokens):
  x=next(x for x in rows if x['name']==name and x['method']==k)
  extra.append(dict(name=name,method=k,token=y,correct=x['optimal'],flip=int(y[0]!=x['decision']),exact=int(y[1:]==x['linked']),bad=int(y[0]=='A' and x['optimal']=='K'),miss=int(y[0]=='K' and x['optimal']=='A'),loss=abs(x['saving']-x['bill'])*int(y[0]!=x['optimal'])))
 print(k,{f:sum(x[f] for x in extra if x['method']==k) for f in ('flip','exact','bad','miss','loss')})
write('repeat.csv',extra)
sensitivity=[]
for method in ['H','I','metadata','majority']:
 for count in (4,8,12):
  w={'single':(16-count)/12,'copy':count/4,'control':1}
  part=[x for x in rows if x['method']==method]
  sensitivity.append(dict(method=method,copy_correct_out_of_16=count,weighted_errors=round(sum(w[x['kind']]*(x['bad']+x['miss']) for x in part),2),loss=round(sum(w[x['kind']]*x['loss'] for x in part),2)))
write('sensitivity.csv',sensitivity)
