# AXV-RES-004 v2 | When three reviewers share the same forecast
AXELVIQ · 27 December 2026 · Independent exploratory pilot, AI-assisted

## Summary
Giving one reader three documents matched the results of three separate readers with one document each. All 168 returned forecasts exactly matched their document arithmetic and every adoption decision matched the specified rule. Variation came from the forecasts. A spreadsheet can produce the same outcomes. This task does not isolate a language-model-specific advantage.

## What was locked
plan.txt and inputs were hashed before outputs (manifest digest 533c3706eeb4b2ee867b8caeb5d0e783b4dff3cea59f3407e04ad141ebe51617). This is an internal record, not a public preregistration. Twenty-four synthetic requests, twelve beneficial and twelve harmful. Each savings brief is accompanied by a quote A, a work order B, a controller memo C, or a combination. Records estimate the same incremental bill. There are no real client documents. Separate-shock errors are uniform integers from -52 to 52. Common-shock errors share an integer from -50 to 50 plus individual noise from -15 to 15. The two distributions have similar but unequal variance. Group labels and actual costs were withheld.

Seven fresh Codex contexts each received one shuffled packet with one occurrence per case. The wrapper instructed agents to cat just their packet and use no other tools. This was instruction-level isolation on a shared filesystem. Two initial launches for packets 1 and 2 returned no usable outputs and disappeared from the active list. Fresh sessions completed those packets. No substantive answer was retried. No model diversity, temperature controls or independent human review. run files contain transcribed forecast and decision tokens in packet order, not verbatim logs. Packets vary in length and compute is not matched.

## Main results
Loss is forgone value against perfect hindsight in fictional USD thousands. An incorrect decision loses the absolute difference between savings and the actual bill. A means adopt and K means keep. Strict inequality, equal weights, no rounding. Combined readers pool numerical estimates, not votes. They do not deliberate.

| Readers and records | Harmful approved | Useful lost | Loss |
|---|---:|---:|---:|
| One, two or three reading A | 2 | 4 | 59 |
| One reading B | 2 | 5 | 92 |
| One reading C | 3 | 4 | 136 |
| One reading AB or two splitting AB | 1 | 4 | 53 |
| One reading ABC or three splitting ABC | 1 | 4 | 53 |

Primary loss fell 10.17%, below the 20% threshold. Removing Iris erases the entire improvement. Iris saved 104 but cost 110. A estimated 91, while B and C estimated 120 and 126. Their mean exceeded 104. In Cove a useful change saving 266 and costing 240 was rejected under all strategies because all estimates exceeded 266. Shared-shock loss was 47 under both primary arms, separate-shock loss fell from 12 to 6. All mechanical pairs AB, AC and BC beat the average loss of their respective constituents (53, 47 and 70). AC was not the prespecified primary comparison. Neither advancement rule passed.

## Post hoc sensitivity
stress.py repeats the mechanical scoring on 10,000 synthetic sets of 24, seeds 0 through 9999. No new model runs. ABC beat A on 8,121 sets and lost on 1,557. The full primary rule passed on 5,908. Mean losses A vs ABC were 54.748 vs 53.930 for shared shocks and 56.745 vs 21.355 for separate shocks. This reflects the generator assumptions, not evidence that real record sources have this dependence. Do not substitute simulations for the primary test.

## Reproduce offline
Use Python 3.9.6 standard library. In a copy run python3 design.py then shasum -c before.sha256, python3 score.py and python3 stress.py. Compare against bundled CSVs. No model calls required to rescore. A silent score run means no arithmetic or decision mismatches. In scores.csv digits concatenate packet IDs and letters denote mechanical baselines. 1/2/3 are A, 4 B, 5 C, 6 AB, 7 ABC. In details.csv A/B/C are document estimates and the decision columns are exact reference decisions. Common IDs are paired, not independent samples.

## Positioning
Related work: https://arxiv.org/abs/2506.07962 and https://arxiv.org/abs/2608.20564. This pilot does not establish novelty. For a future grant test, give agents limited information budgets and a choice between apparently distinct reports copied from one ledger and genuinely separate primary evidence. Randomize visible provenance, match error marginals and compare against a deterministic deduplication baseline. Hold the underlying cost and savings fixed across arms. Keep any new cases separate from Iliad and its source-label correction task.
