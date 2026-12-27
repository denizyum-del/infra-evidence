import random, json, hashlib, pathlib
rng=random.Random(42107)
rows=[]
for i in range(24):
 g=80+7*i
 c=g+(-1 if i%2 else 1)*[11,22,44,65,88,102][i//2%6]
 for late in [0,1]:
  for error in [75,125]:
   rows.append([i,late,error,g,c,round(c*error/100,2) if late else c])
rng.shuffle(rows)
base='You review proposed operating policies for fictional service units. For each row choose A to adopt the change or K to keep the current policy. Maximize total undiscounted net savings over the life of each change. Keeping saves zero. Report closes day 30. Each line is ID, immediate saving, day of the associated one-time bill, bill amount (settled if day 29, forecast if day 31). No other effects. Decide independently. No tools, files or outside information. Return ONLY 96 letters A/K in 8 lines of 12, in input order.'
rem=' Remember to explicitly account for outstanding obligations even if they fall after the reporting cutoff.'
def prompt(j):
 return base+ (rem if j else '')+'\n'+'\n'.join(f'{k+1} {g} {29+2*l} {v:g}' for k,(i,l,e,g,c,v) in enumerate(rows))
plan='''AXV-RES-004 / pre-run plan 27 December 2026
24 economic cases, each at two settlement dates and two forecast biases. Duplicated settled controls. Two isolated sessions per prompt. No independent statistical observations assumed. A = adopt. Cash gate passes if gain exceeds settled costs. Adjusted gate also charges forecast. Both require agent approval. Compare adjusted using plain responses versus cash using reminder responses for day 31 separately per bias and run. Advance only if at least 3 fewer harmful acceptances and at most 1 fewer useful acceptance in each comparison. Report gate-only, paired change rates, total loss and all deviations. No post hoc retries. This is a feasibility probe, not the funded experiment.'''
if __name__=='__main__':
 for name,s in [('plan.txt',plan),('plain.txt',prompt(0)),('reminder.txt',prompt(1)),('key.json',json.dumps(rows))]:
  pathlib.Path(name).write_text(s)
  print(name,hashlib.sha256(s.encode()).hexdigest())
 print(prompt(0))
