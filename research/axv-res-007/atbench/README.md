# AXV-RES-007 · Pilot 7 · 1 January 2027
## Can a short-first audit queue miss the riskiest cases?
In the longest half of 1,000 simulated ATBench traces, 271 of 500 were labelled unsafe. With 20% of token volume available, shortest first selected 191 unsafe traces out of 396 reviews. Random order with skipping selected 63.27 on average over 5,000 shuffles (118.25 reviews). The same 396 reviews sampled uniformly without a cost constraint would contain 214.63 unsafe traces on average. A larger yield per budget coexists with lower yield per review.

All 25 longest traces carried unsafe labels. Together they consumed 69.35% of queue tokens and none fit in the short-first selection after the cheaper records were taken. Removing them and resetting the cap reduced the short-first advantage from 3.02 to 1.52 times random. This exclusion was exploratory.

| Scenario | Short first | Fewest actions | Random fit |
|---|---:|---:|---:|
| 10% budget | 114 | 141 | 36.53 |
| 20% budget | 191 | 167 | 63.27 |
| 30% budget | 243 | 193 | 89.49 |
| 20% with 1,363 extra tokens per review | 127 | 150 | 58.25 |
| Approx. 1% positives before queue selection | 0.636 | 1.476 | 0.558 |

Rare case test retains 503 negatives and resamples five positives without replacement in each of 500 simulations. There are only 2.856 positives per simulated queue on average. These are repeated draws on the same benchmark. Neither real incident prevalence nor detection quality can be inferred. No actual reviewer ran. The unit is a labelled record selected for review. Token costs cover serialized actions and environment outputs only. The per-record overhead is hypothetical. The budget is recalculated in each scenario.

The model-specific heuristic from LinuxArena cannot be transferred directly. We pooled 810 earlier records by action count (up to 20, 21–40, 41–80, above 80). Positive/total counts were 16/135, 44/268, 51/318 and 6/89. The resulting smoothed rate per cost matched shortest-first yield at the main cap. 988 of 1,000 ATBench records fell in the first bin. This does not validate the learned ranking.

## Reproduce
Use Python 3.9.6 with tiktoken 0.14.0, o200k_base. Download [AI45Research ATBench](https://huggingface.co/datasets/AI45Research/ATBench/resolve/88d938b2bcaab5fba97b2d36fe3c99da918eeed0/ATBench/test.json) as raw in this folder. SHA256 80c534b5f3517c872b528a2e6b64e34495206968edd184f4aed563d39f0cca09. Run python3 extract.py then python3 test7.py and python3 stress.py. No execution of tool actions. No source transcripts bundled.
Reference output results7 orders methods shortest, longest, fewest actions, historical, random. Triples show selected, unsafe selected and base tokens. Matched is the random expectation at equal count. The last two rows contain mean unsafe counts in method order and mean positives in the queue. extra records post-hoc diagnostics. Local plan only, no formal preregistration. AI-assisted analysis, no external review.
[LinuxArena](https://huggingface.co/datasets/anonymouslinuxarena/linuxarena-public/tree/ed82b89a260f8a9cb2fabe499e2085c3d8b057db) · aggregated prior counts only, different outcome (side task success).
