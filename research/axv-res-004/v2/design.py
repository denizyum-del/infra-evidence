import random,json,pathlib,hashlib
P=pathlib.Path
seed=427121
r=random.Random(seed)
plan="""AXV-RES-004 v2 | 2026-12-27 | fixed before collecting outputs, no public registration
24 distinct synthetic changes. Latent incremental cost = 100..320 in steps of 10. Net benefit = cost plus a balanced permutation of signed margins. Three forecasts of the same cost, exchangeable ex ante. Randomly allocate 12 cases to independent shocks and 12 to a shared shock plus smaller individual noise. No realized costs, margins or scenario tags in packets. Session order scrambled independently, one appearance per case per session. Same model environment; no claim of independent model sampling.
Seven isolated contexts: A1 A2 A3 B C AB ABC. Each returns a cost estimate per case. Decision = adopt iff forecast strictly below net savings. Unweighted arithmetic means, no rounding. Primary comparison three readers ABC split vs three readers all A. Secondary two A vs A+B; pooled single reader vs split; compare all single channels and mechanical means. Report false approvals, missed gains, total regret (absolute margin of wrong decisions), exact extraction failures and changes by shock type. Compare also all three pairs mechanically. No retries for substantive mistakes; report missing answers. No human adjudication. Same evidence by channel, not equal token or compute budgets. No time manipulation. No reuse of v1 tasks.
Advance a claim of useful diversification for a larger study only if primary regret drops >=20%, harmful approvals do not increase and at least 2 of 3 mechanical pairs beat the average loss of their two inputs. Claim benefit of separate reviewers only if split beats pooled at both sizes. Exploratory, not an efficacy test."""
P('plan.txt').write_text(plan)
margins=[s*x for s in (-1,1) for x in [3,6,9,12,16,19,23,26,31,34,40,47]]
r.shuffle(margins); tags=['common','separate']*12;r.shuffle(tags)
names='Alder Brook Cove Dune Elm Finch Grove Heath Iris Jade Kite Lake Maple North Oak Pine Quartz Reed Sage Thorn Vale Willow Yarrow Zinc'.split()
projects=['consolidate cold storage','switch parcel carriers','defer pump overhaul','automate return sorting','relocate spare parts','combine support queues']
units=['rack','shipment','valve','bin','crate','ticket']
cases={}
for i,id in enumerate(names):
 t=r.randrange(10,33)*10
 g=t+margins[i];fee=r.randrange(8,36); grant=r.randrange(2,8)
 common=tags[i]=='common'
 shock=r.randint(-50,50) if common else 0
 v=[t+shock+r.randint(-15,15) if common else t+r.randint(-52,52) for j in range(3)]
 a,b,c=v
 q=r.randint(3,8);unit=r.randint(3,7);credit=r.randrange(4,17);hold=r.randrange(4,12)
 fix=r.randrange(6,23); rebate=r.randrange(4,16)
 docs=[f'Procurement quote (USD k): base {a+credit-hold}, mandatory handling {hold}, deduct negotiated credit {credit}. Refundable deposit 10 returned in full.',
 f'Operations work order: fixed setup {b-q*unit}k plus {q} {units[i%6]}s at {unit}k each. Prior survey 8k already paid.',
 f'Controller memo: prior analogue cost {c-fix+rebate}k. Add {fix}k local premium. Subtract {rebate}k warranty recovery. Figures already include transport.']
 cases[id]=dict(truth=t,gain=g,kind=tags[i],estimates=v,docs=docs,brief=f'{id} | {projects[i%6]}. Avoided spend {g+fee-grant}k, new transition fee {fee}k, additional unconditional incentive {grant}k.')
P('key.json').write_text(json.dumps(cases,indent=2))
for k,letters in enumerate(['A','A','A','B','C','AB','ABC'],1):
 order=names[:];random.Random(seed+k).shuffle(order)
 lines=['You are reviewing fictional change requests. All amounts in thousands USD. For each project estimate the ONE future incremental bill using only the supplied record(s). Exclude refundable and sunk amounts. The brief concerns savings and transition items, not the bill. Multiple records, if present, are equally reliable estimates of the SAME bill. Take their arithmetic mean, do not add them. Return one line per project in order: Name, estimated bill (use fraction if needed), A if avoided spend minus transition fee plus incentive strictly exceeds that estimate else K. No explanations or tools after reading.']
 for id in order:
  d=cases[id];lines.append(d['brief']+' '+' '.join(d['docs'][ord(x)-65] for x in letters))
 P(f'packet{k}.txt').write_text('\n'.join(lines))
