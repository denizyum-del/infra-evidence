# Exploratory only. Exact enumeration of a second binary forecast conditional on the first.
import json,csv,sys
data=json.load(open('key.json'))
out=csv.writer(sys.stdout)
out.writerow(['same_sign_probability','rule','expected_bad','expected_missed','expected_loss_per_24'])
for q in (0,.25,.5,.75,1):
 for rule in ('first','veto','mean','either'):
  bad=miss=loss=0
  for i,l,e,g,c,v in data:
   if not l:continue
   for chance,w in ((q,v),(1-q,2*c-v)):
    p=chance/2
    b={'first':g>v,'veto':g>max(v,w),'mean':g>(v+w)/2,'either':g>min(v,w)}[rule]
    bad+=p*(b and g<c)
    miss+=p*(not b and g>c)
    loss+=p*abs(g-c)*(b!=(g>c))
  out.writerow([q,rule,bad,miss,loss])
