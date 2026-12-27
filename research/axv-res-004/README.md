# When five reports contain only three observations

**AXELVIQ Research · AXV-RES-004 · 27 December 2026**  
Denys Solomko · Independent exploratory research with AI assistance

Five departments estimate the cost of a battery replacement. Three forecasts exceed the expected saving of 245. The other two both say 240. The three higher estimates share one observation, while the two lower estimates come from separate records. Would you approve the change?

In this fictional case, **Iris**, a vote by independent origin approves the change. The final bill is 257. Counting every document would have saved 12. Recognizing a shared source and knowing which source to trust are different problems.

## Three experiments, three decisions

| Pilot | What changed | Main observation |
|---|---|---|
| [1 · Delayed bills](v1/) | Add a reminder or a second check using the same estimate | The check reversed no decisions. |
| [2 · Separate forecasts](v2/) | Split the same evidence across readers | One reader with all three documents matched three readers with one each. |
| [3 · Shared origins](v3/) | Reveal time and sample counts in different formats | Errors fell from 14 to 5 in 24 cases. A fixed rule made 4. |

These are separate task sets. Do not pool their scores. Each change has a known simulated saving and a bill. A bad approval loses the excess cost. A missed opportunity loses the saving forgone. All losses below are fictional thousands of US dollars.

### 1 · Does a second check catch a bad forecast?

Four sessions each reviewed 96 rows derived from 24 cases. When future bills were understated by 25%, all four accepted six harmful changes. With a 25% overestimate they missed three useful changes. Every decision matched the displayed arithmetic. The same estimate drove both the reviewer and the extra check. Moving the bill past the cutoff also changed its certainty, so the design cannot isolate the effect of time. [Scoring table](v1/results.csv)

### 2 · Does a second reader add information?

Seven sessions reviewed 24 changes apiece. Three readers of the same quote made the same six errors as one reader. Combining three records reduced loss from 59 to 53, below the planned 20% improvement. A single case accounted for the difference. Combining the records in one prompt and averaging separate readers produced identical decisions. All 168 estimates matched the reference arithmetic. [Per-case records](v2/details.csv)

### 3 · Can a reader spot duplicate evidence?

Each of 24 briefs contained five departmental forecasts. Three reused one observation. The task explicitly asked readers to look for related records. For example, 14:55 and minute 895 refer to the same time. Times and counts each uniquely identified origins within a case. No test involved missing or colliding identifiers.

| Information available | Exact groups / 24 | Harmful approvals | Missed gains | Loss |
|---|---:|---:|---:|---:|
| Figures only | 6 | 6 | 8 | 199 |
| Time and sample count | 24 | 2 | 3 | 62 |
| Explicit identifiers | 24 | 2 | 3 | 62 |
| Time and count plus voting instructions | 24 | 2 | 2 | 43 |
| Fixed grouping and voting rule | 24 | 2 | 2 | 43 |

The rule groups matching records, takes the median within each group and gives each origin one vote. Two further sessions repeated the first comparison in matched alphabetical order. Errors remained 14 and 5 on the same cases. [Primary results](v3/scores.csv) · [Repeat](v3/repeat.csv)

**The case mix matters.** In 12 of 16 direct conflicts, the two separate observations were right by design. The other eight briefs were controls. Reweighting the conflicts to an even split gives both voting rules eight weighted errors. When the repeated source is right in 12 conflicts, document voting makes four weighted errors and origin voting makes twelve. This is a sensitivity calculation on recorded outcomes. [Weights and results](v3/sensitivity.csv)

## Scope and reproducibility

These pilots test simplified decision rules in a single model environment. Sessions were instructed to read only assigned packets in shared storage. Outputs are transcribed decisions, not independent human validation. Plans were recorded locally without public preregistration. The results do not establish an advantage over deterministic checks or predict financial returns.

Run the commands below from this directory in a disposable copy using Python 3.9.6. No API credentials, network or model calls are needed. Scoring replays saved answers. Per-pilot READMEs describe generation and assumptions.

```sh
set -e
(cd v1 && python3 score.py > results.csv && python3 sensitivity.py > sensitivity.csv && shasum -c SHA256SUMS)
(cd v2 && python3 score.py && python3 stress.py && shasum -c SHA256SUMS)
(cd v3 && python3 extra.py && shasum -c SHA256SUMS)
```

## Related work

[Correlated Errors in Large Language Models](https://arxiv.org/abs/2506.07962) examines agreement in model errors. [Consilience](https://arxiv.org/abs/2608.20564) studies communication when evidence is distributed. Our narrower question is how the origin of a report affects a simulated investment decision.

[AXELVIQ](https://axelviq.com/#research) · [Infra Evidence](../../)
