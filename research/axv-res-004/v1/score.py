import json,pathlib,csv,sys
read=lambda f:pathlib.Path(f).read_text()
rows=json.loads(read('key.json'))
assert len(rows)==96
out=csv.writer(sys.stdout)
out.writerow(['run','rule','forecast_pct','late_bad_adopted','late_good_rejected','late_loss','early_errors','flips','agent_disagreements_with_estimate_all96'])
for run in (1,2):
 for rule,name,gate in [('cash only',None,0),('adjusted only',None,1),('plain cash','plain',0),('reminder cash','reminder',0),('plain adjusted','plain',1)]:
  a=''.join(read(name+str(run)+'.out').split()) if name else 'A'*96
  assert len(a)==96 and set(a)<=set('AK')
  diff=sum((x=='A')!=(g>v) for x,(_,l,e,g,c,v) in zip(a,rows))
  for bias in (75,125):
   cases={}
   for x,(i,l,e,g,c,v) in zip(a,rows):
    if e==bias:cases[i,l]=(g-c,x=='A' and g>(v if gate or not l else 0))
   z=[cases[i,1] for i in range(24)]
   out.writerow([run,rule,bias,sum(v<0 and b for v,b in z),sum(v>0 and not b for v,b in z),sum(abs(v) for v,b in z if b!=(v>0)),sum((v>0)!=b for (i,l),(v,b) in cases.items() if not l),sum(cases[i,0][1]!=cases[i,1][1] for i in range(24)),diff if name else ''])
