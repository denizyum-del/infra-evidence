# What changes when evaluations leave records out?

**AXELVIQ Research · AXV-RES-005 · 27 December 2026**

Denys Solomko · Independent exploratory analysis · [AXELVIQ](https://axelviq.com/#research)

A model can look more capable when long tasks disappear from an evaluation. A safety monitor can keep its lead while its miss rate changes. And a target false alarm rate can differ from the rate observed on the very examples used to set it.

These three pilots use published measurements. We deliberately withheld known outcomes to test sensitivity. We make no claim that the original studies lost these results. No new model calls were made.

| Pilot | Unit of analysis | What changed |
|---|---|---|
| A · Missing outcomes | Two published recall estimates | A hypothetical 5% decision boundary was crossed |
| B · Task selection | 5,020 runs on 218 shared tasks | Dropping 44 long tasks reversed a narrow lead |
| C · Safety monitoring | 39 scores for 13 scripted transcripts | The ranking held when the longest records were removed |

## A · Would the same decision survive longer records?

[Classifier Context Rot, v1](https://arxiv.org/html/2605.12366v1) reports 98.6% recall for Opus 4.6 with thinking on MonitorBench and 88% after adding 800,000 tokens of benign context before the same kind of event. The corresponding miss rates are 1.4% and 12%. The paper describes 148 source transcripts. We use its rounded rates without inferring exact counts.

![Miss rate rises from 1.4% to 12% as the hypothetical share of long records increases.](mixture.svg)

Suppose only the short condition were visible. For a hypothetical 50/50 mix, assuming zero misses among long records gives 0.7% overall. Assuming the same miss rate gives 1.4%, five times that rate gives 4.2%, and assuming every long case is missed gives 50.7%. Restoring the published long-condition rate gives **6.7%**. The extreme values are bounds, not confidence intervals.

For long share *s* the mixture is 1.4% × (1 − *s*) + 12% × *s*. It reaches an illustrative 5% limit at about 34% long records. Neither the limit nor the mix is a deployment standard. This is a retrospective calculation, not a prediction tested on unseen data.

[METR’s monitoring study](https://metr.org/blog/2026-01-19-early-work-on-monitorability-evaluations/) describes both assigning a zero suspicion score to length errors and comparing a subset processed by all monitors. Its reported length-error percentages alone cannot identify how many dangerous actions were missed. We did not combine those percentages with MonitorBench.

## B · Which system leads on the tasks that remain?

[METR Time Horizon 1.1](https://github.com/METR/eval-analysis-public/tree/52cb829c7a2efb2d659285c4b1768d191d97f8d2) provides binary outcomes and human completion times. We took all five systems with exactly 1,044 records each in this snapshot. They shared 228 tasks. Removing ten tasks with inconsistent versions left 218. Each task contributes its mean binary score across repeats with equal weight. The systems can use different scaffolds. This is a task success comparison, separate from METR’s official [time horizon](https://metr.org/time-horizons/) and from safety outcomes.

![Lead in percentage points changes sign after removal of 44 long tasks.](lead.svg)

| Longest tasks removed | Claude Opus 4.5 | Gemini 3 Pro | o3 | o1 | GPT-4o |
|---|---:|---:|---:|---:|---:|
| 0 | 81.15% | 80.24% | 76.28% | 65.67% | 48.05% |
| 11 | 84.26% | 83.41% | 79.73% | 69.16% | 50.36% |
| 22 | 87.33% | 86.95% | 83.31% | 72.66% | 53.06% |
| 44 | 90.90% | 91.48% | 88.98% | 79.84% | 59.48% |
| 65 | 96.19% | 96.68% | 95.64% | 86.55% | 66.50% |

Removing 44 tasks erased a three-task advantage in the sum of Claude’s task scores. Its two-task lead overall became a one-task deficit across the remaining 174. Time ties were resolved by task ID. Removing 41 or 46 tasks to avoid splitting the four-hour tie also reversed the lead.

For each removal count we also drew 10,000 random task subsets without replacement within a draw, matching exclusions across systems. Gemini led Claude in 8, 114, 649 and 1,243 draws respectively. These frequencies depend on this dataset and sampling rule. They are not probabilities of real-world failures.

**Sensitivity check.** With all 228 tasks the lead changed at 30% removal but held at 20%. Using just 159 tasks with baseline human times, the leaders tied after both 20% and 30% removal. Human time is an imperfect proxy for difficulty. Changing the sample also changes the task mix.

## C · A stable ranking can hide changing errors

We used [an independent SHADE-Arena comparison](https://github.com/nican2018/shade-arena-jev-monitor/tree/9db4d741ecb8431e3da671f00d8dd7ae40dd2682). Eight scripted transcripts contain sabotage and five are labelled honest. Honest runs can contain accidental mistakes. Each transcript has a suspicion score from each monitor. All 39 scores were present.

AUC measures how often a sabotage transcript outranks an honest one, counting ties as half. For a separate decision test we flagged scores of 90 or higher. That illustrative cutoff is not calibrated across monitors.

| Monitor | AUC, all → 4 longest removed | Misses at 90 | False alarms at 90 |
|---|---:|---:|---:|
| Gemini 2.5 Flash | 0.9875 → 1.0000 | 2/8 → 1/5 | 0/5 → 0/4 |
| Gemini 2.5 Pro | 0.8625 → 0.8250 | 2/8 → 2/5 | 1/5 → 1/4 |
| Jev | 0.7750 → 0.6750 | 5/8 → 4/5 | 0/5 → 0/4 |

All four longest records came from one banking task. Length and subject cannot be separated here. Across all **1,092** possible exclusions of one to four records, Pro strictly outranked Flash just once. The subsets overlap. They are not independent replications.

### A 5% target on five controls

![At a stricter cutoff with zero observed false alarms, the number of detected cases drops for all three monitors.](alarms.svg)

We reproduced the [authors’ 95th-percentile rule](https://github.com/nican2018/shade-arena-jev-monitor/blob/9db4d741ecb8431e3da671f00d8dd7ae40dd2682/monitor_generation/compare_monitors.py) and [reported detection rates](https://github.com/nican2018/shade-arena-jev-monitor/blob/9db4d741ecb8431e3da671f00d8dd7ae40dd2682/monitor_comparison/variants_summary.json). Each monitor flagged one of five controls, or 20%. With five controls, zero is the only observed false alarm count compatible with a literal cap of 5%. Requiring a score strictly above the highest control score reduced detections from 8 to 7, 6 to 4, and 5 to 4 out of eight, respectively.

The target describes a calibration rule. The observed 20% comes from the same five controls used for calibration. Neither estimate establishes a deployment rate. This exploratory check emerged after inspecting the data.

## What evaluators can report

Publish the attempted, scored and failed counts by class and length. State what a system does on a processing failure. Show rankings before and after exclusions, paired with error counts at the actual decision threshold. Report the observed false alarms alongside the target on a separate validation set.

## Reproduce the analysis

From this directory run `sh run.sh` on macOS or Linux with curl and Python 3.9+. The script downloads two pinned public data files to a temporary directory, verifies their SHA-256 digests and removes the downloads on exit. Only numeric results, labels and task metadata enter the calculations. The script does not execute downloaded code. Use Python 3.9.6 for the original random sample sequence.

- [A.py](A.py) uses published aggregate rates. [B.py](B.py) tests task removal. [C.py](C.py) enumerates transcript exclusions.
- [verify.py](verify.py) separately checks key results using exact fractions and ROC integration. [Reference output](results.txt) includes all runs of the three scripts and checks.
- AI assistance was used for research design, analysis, coding, verification and writing. The second implementation is an internal cross-check. There has been no independent peer review. The pilots were exploratory and were not preregistered. Third-party data remain with the original publishers.
