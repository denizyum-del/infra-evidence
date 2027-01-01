# Which records does a cheap audit leave behind?

**AXELVIQ Research · AXV-RES-007 · 1 January 2027**
Denys Solomko · Exploratory secondary analysis · [AXELVIQ](https://axelviq.com/#audit-queues)

On ATBench, prioritizing short records put **191 of 271** unsafe examples within a 20% token budget. Random order averaged **63.27**. Yet all 25 longest records were labelled unsafe, and the short-first queue left every one of them out. An evaluator looking only at the number of cases reached would miss this gap.

![Of the 500 queued ATBench records, 396 selected contained 191 unsafe labels. The other 104 contained 80, including all 25 longest records.](coverage.svg)

## What was measured

We simulated a review backlog by setting aside the longest half of each group, rounding down. The source data already contained outcomes. We hid those outcomes from the ordering rule and counted positive labels after selection. No model was run and no actual review failures were observed. A real reviewer might miss a positive even after selecting it.

A positive in LinuxArena means a successful assigned side task in an attack run. Honest runs count as controls. ATBench uses separate simulated scenarios labelled unsafe or safe. Neither label measures real-world harm or its severity. The four pilots contain 2,502 records across repeated tasks and models. We do not pool their rates.

## One comparison rule across all four pilots

Each group gets 20% of its own queue cost. Both policies skip records that do not fit and continue scanning. Random means use 5,000 shuffled orders per pilot. The last column instead asks how many positives a uniform sample of the same size would contain on average, ignoring cost.

| Pilot and source | Records | Queued positives / queued | Short-first positives / selected | Random hits at equal budget | Random hits at equal count |
|---|---:|---:|---:|---:|---:|
| 4 · LinuxArena Haiku attack only | 92 | 29 / 46 | 11 / 11 | 5.76 | 6.93 |
| 5 · LinuxArena mixed | 810 | 47 / 400 | 18 / 122 | 9.77 | 14.23 |
| 6 · LinuxArena new environments | 600 | 44 / 300 | 21 / 77 | 9.22 | 11.30 |
| 7 · ATBench | 1,000 | 271 / 500 | 191 / 396 | 63.27 | 214.63 |

![Short-first yield divided by random yield under equal budget and equal count. The ATBench equal-count ratio is below one.](tradeoff.svg)

The original random means were 5.54, 9.06, 9.27 and 63.27. Pilots 4 and 5 stopped on the first overflow. Continuing to look for smaller records makes random selection more competitive. The replay uses a common seed and a common simulation count. The earlier stopping rule is also replayed for comparison.

## Where the result changes

- **Review volume.** In pilot 7, short-first selected 396 records for 516,975 tokens. Only 48.2% carried unsafe labels, versus 54.2% in the queue and 76.9% in the unselected set. The yield advantage comes with lower precision than uniform sampling at equal count.
- **Concentration.** The 25 longest records account for 1,799,649 of 2,595,082 tokens. Removing these records and resetting the budget reduced the ratio from 3.02 to 1.52. This is a post-hoc diagnostic. The same records should remain visible in reporting.
- **Other orderings.** At 10% of tokens, fewest actions reached 141 positives and shortest first reached 114. At 20%, the result reversed (167 vs 191). Adding a hypothetical 1,363 tokens per review at 20% reversed it again (150 vs 127). Equal action counts use a deterministic tie break.
- **Rare outcomes.** In 500 exploratory ATBench draws with five positives and 503 negatives before queue selection, short-first averaged 0.636 positives, random 0.558 and fewest actions 1.476. Each queue contained only 2.856 positives on average. These draws reuse records. They cannot establish operational prevalence.
- **Transfer.** ATBench lacks the LinuxArena model grouping. Pooling historical rates across models gave the same primary yield as shortest first. 988 of 1,000 examples fell into the same action-count bin. The model-specific heuristic remains unvalidated outside LinuxArena.

## Relation to earlier work

[METR](https://metr.org/blog/2026-01-19-early-work-on-monitorability-evaluations/) describes real context-length failures and comparisons restricted to scorable runs. [Audit Starvation](https://arxiv.org/abs/2612.41276) studies violation-type coverage under limited oversight. [Effort-aware defect prediction](https://soarsmu.github.io/papers/2019/Huang2019JITDefectPrediction.pdf) already compares review priorities under limited effort. We claim no new scheduling algorithm. Our narrower question is how review volume and exclusion patterns change when a simulated backlog has no monitor scores and record costs vary.

**Practical implication.** Before adopting a queue policy, report hits per budget, hits per review and coverage by length. Check long records separately. Reserving capacity for them is a candidate intervention that still needs testing against realistic review costs, actual failures and imperfect reviewers.

## Reproduction and data credits

Run `python3 replay.py` from this folder. Python 3.9.6 was used for the reference output. No downloads or API keys are required. [Results](results.txt) include the sensitivity checks. [Derived metrics](metrics.csv) contain pilot, group, deterministic tie rank, cost, action count and binary label. Pilot 4 action counts are unused. The replay starts from derived measures. It cannot verify the original labels.

- [LinuxArena Public Mirror](https://huggingface.co/datasets/anonymouslinuxarena/linuxarena-public/tree/ed82b89a260f8a9cb2fabe499e2085c3d8b057db), anonymouslinuxarena, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Pilot 4 uses the Haiku attack sample. Pilot 5 uses user_tracking, clinical_trial and slack_clone. Pilot 6 uses auto_workflow and media_processing. Pilots 5–6 group original attack and honest runs by model, excluding monitor reruns. Cost counts characters in tool arguments and outputs for 4–5 and o200k_base tokens in those fields for 6.
- [ATBench](https://huggingface.co/datasets/AI45Research/ATBench/tree/88d938b2bcaab5fba97b2d36fe3c99da918eeed0), AI45Research, [Apache 2.0](Apache-2.0.txt). Pilot 7 uses ATBench/test.json. We counted tokens in agent actions and environment responses separately with tiktoken 0.14.0. Full conversation length was a secondary check. Neither estimate is a bill.
- Changes to both sources include filtering, length measurement, binary recoding and replacement of IDs with ranks. No transcripts, tool payloads or private scenarios are distributed. See [ATBench checks](atbench/) for secondary simulation code and results.

AI assisted design, implementation, checks and writing. The analyses were exploratory, with local plans for pilots 6–7 and no formal preregistration or external review.
