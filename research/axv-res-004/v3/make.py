import random,hashlib
from pathlib import Path
r=random.Random(274031)
plan="""AXV-RES-004 v3 | 27 December 2026 | internal plan before runs
24 fictional cases, each with a 3:2 cost vote. Always three reports share one upstream estimate plus two separate estimates. 16 conflicts (copy group unanimous vs two singles), of which 12 favor the singles in hindsight, 4 favor the copies. 8 controls: one copy crosses threshold and agrees with both singles. Balanced action directions. Costs deliberately constructed, not sampled from commerce.
Four fresh contexts, one shuffled packet each. H hides links; I shows indirect matching metadata; E explicit source IDs; G same indirect evidence plus a prompt to trace sources. Choose recommendations freely. Also identify the linked triple or mark unknown. One view per case per context. No key in prompts. No answer-based retries. Primary I vs H: require >=4 fewer wrong actions, lower total regret, no increase in harmful approvals, >=18 exact triples of 24. G vs I exploratory. Controls: document majority, always minority, one vote per known source (median within group) and fixed metadata matching. Report control and conflict strata, including correct copies. Missing decisions count wrong. Record differences; no model population inference. Cost regret = absolute difference between realized cost and benefit on wrong decisions, in fictional USD thousands. Advance only to a research lead if primary passes; require incremental value over deterministic baseline before proposing funding for an AI intervention."""
Path('plan.txt').write_text(plan)
authors=['buyer','scheduler','auditor','engineer','manager']
projects=['warehouse move','dispatch upgrade','battery replacement','pump repair','fleet overhaul','cold-room retrofit']
names='Alder Brook Cove Dune Elm Finch Grove Heath Iris Jade Kite Lake Maple North Oak Pine Quartz Reed Sage Thorn Vale Willow Yarrow Zinc'.split()
kinds=[(kind,sign) for kind,count in [('single',6),('copy',2),('control',4)] for sign in (-1,1) for _ in range(count)];r.shuffle(kinds)
cases=[]
for i,(kind,sign) in enumerate(kinds):
 b=r.randint(105,330);t=b+sign*r.randint(4,24)
 d=sign if kind=='copy' else -sign
 v=[b+d*r.randint(3,14) for j in range(3)]+[b-d*r.randint(4,14) for j in range(2)]
 if kind=='control':v[2]=b-d*r.randint(1,3)
 codes=r.sample(range(100,999),3); times=r.sample(range(8*60,17*60),3);counts=r.sample(range(20,99),3)
 entries=[(v[j],max(0,j-2)) for j in range(5)];r.shuffle(entries)
 cases.append((names[i],projects[i%6],b,t,kind,entries,codes,times,counts))
import json
Path('key.json').write_text(json.dumps(cases,indent=1))
for mode in 'HIEG':
 header="""Review unrelated fictional investment briefs. All amounts USD thousands. Approve A if you expect the final bill to be below the certain saving, else decline K. Minimize total financial loss. Five departments forecast the same bill with comparable reliability and may reuse upstream records with small adjustments. No author has priority. Use your judgment. For each case give the decision and identify which reports share one original observation if supported, otherwise ?. Use report positions 1-5. Output one line per case in given order: Name A 135 or Name K ? (format examples only). Then briefly explain your reasoning for the first two cases. No tools after reading."""
 if mode in 'IG':header+=' An observation records a capture time and sample size. Departments use different notations. Times are local, 24-hour or minutes from midnight. Sample size may be shown as the sum of two batches.'
 if mode=='G':header+=' Normalize times and sample counts, trace dependencies and give each distinct underlying observation one vote, using its median estimate.'
 lines=[header]; order=cases[:];random.Random(761+ord(mode)).shuffle(order)
 for name,proj,b,t,kind,entries,codes,times,counts in order:
  parts=[]
  for j,(cost,o) in enumerate(entries):
   m=times[o];n=counts[o]
   time=f'{m//60:02}:{m%60:02}' if j%2==0 else f'min{m}'
   cnt=str(n) if j in (0,3) else f'{n-9}+9'
   note={'H':'','E':f' record {codes[o]}','I':f' {time} n={cnt}','G':f' {time} n={cnt}'}[mode]
   parts.append(f'{j+1} {authors[j]} {cost}{note}')
  lines.append(f'{name} {proj} saves {b} | '+' | '.join(parts))
 Path(mode+'.txt').write_text('\n'.join(lines))
