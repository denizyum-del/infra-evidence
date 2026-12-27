# AXV-RES-004 | When a second check sees the same bill
27 December 2026 · AXELVIQ · exploratory feasibility study · no external spend

## Decision
Stop the original proposal before the five-generation phase. Neither forecast condition met the prespecified threshold in plan.txt. Do not treat the earlier deterministic 128-row illustration as model evidence. Do not use the historical budget as an award.

## Design and observations
Four fresh Codex subagent sessions without parent conversation context were instructed to read just their assigned prompt via cat and answer without additional tools. Two received plain.txt and two reminder.txt. The instruction to read the prompt preceded the no-tools instruction inside it. Keys were not supplied in prompts. Files shared a workspace, so this was instruction-based blinding, not access isolation. The four final strings were identical. Matching strings are stored separately by copying the corresponding identical response for the second run. One model environment, no controlled sampling settings or human validation. Responses were batched, not independent samples.

24 distinct synthetic numerical policies × two bill dates × two forecast biases = 96 rows per prompt. Day 29 controls repeat exactly apart from IDs. Day 31 uses a forecast instead of the true cost. This confounds time and information quality. Matching across rows might reveal true costs. All four outputs exactly follow the displayed estimate. No evidence of an independent cutoff effect or model learning. The numerical tasks are simpler than a policy rewrite.

Per run, among 12 harmful and 12 useful late changes, each agent-based rule accepted 6 harmful and rejected 0 useful with low estimates, then accepted 0 harmful and rejected 3 useful with high estimates. Loss was 175 and 44 units respectively. All settled controls were correct. The extra gate changed zero agent decisions. At high estimates the reminder arm made no harmful approvals, so a three-error improvement was impossible. This is a floor effect and not proof checks never help.

Example: row 16 saves 80, forecasts 68.25 and ultimately costs 91. A correct comparison still approves a loss of 11. Row 54 saves 87, forecasts 95 and costs 76. Rejection loses 11 of potential savings.

## Exploratory sensitivity, after seeing outcomes
sensitivity.py assigns equal prior weight to low and high forecasts. A second forecast has the same error sign with probability q. Errors are exactly ±25%, so opposite signs cancel by design. At q=0.5 expected loss per 24 is 109.5 using one estimate, 76.75 requiring both approvals, 54.75 averaging costs. At q=1 all tie. This is algebra under assumptions, not another agent result or evidence about actual forecast correlations.

## Reproduction
Use Python 3.9, no packages. Run python3 score.py and python3 sensitivity.py and compare stdout to the CSV files. pilot.py regenerates inputs with seed 42107. key.json columns: zero-based case, late flag, forecast percent, gain, realized cost, displayed bill. A adopts and K keeps. Loss sums absolute realized gain minus cost in magnitude for wrong choices. Gate-only rows repeat for convenience. SHA256SUMS covers the study files, not a timestamp or public preregistration.

## Next design, separate from the failed pilot
Hold information constant, vary report date independently of bill certainty, and split matched variants across sessions. Give a second reviewer a distinct operational record rather than a second copy of the estimate. Use unequal errors and shared shocks. Compare two reviewers with one reviewer seeing both records, under equal token budgets. Estimate incremental realized loss and missed improvements on held-out policies. Include a diagnostic for zero baseline errors. Do not proceed to repeated policy selection until the independent record beats the same-information control. Distinguish from SMB Bench (https://arxiv.org/abs/2611.28158) and from the Iliad source-label proposal. No novelty or funding claim.
