# AXV-RES-004 v3 | Can a reviewer tell when three reports repeat one observation?
AXELVIQ · 27 December 2026 · synthetic pilot · AI-assisted

## Decision
The prespecified information test passed. Do not claim a model advantage or submit the original funding proposal on this evidence. A deterministic rule matched the best agent. The high frequency of misleading majorities was designed into the scenarios.

## Design
24 fictional projects, 12 profitable and 12 loss-making. Each has a saving and five estimates from different departments. Three reuse one observation, with adjusted numbers. Two have separate origins. The forecasts are constructed relative to the correct decision, not statistically independent samples. The population frequency of any scenario is unknown. Every packet tells the reader to look for related reports. This tests prompted detection, not spontaneous skepticism.

H hides origin. I provides matching time and sample counts in different formats. E supplies record IDs. G adds explicit grouping and voting instructions to I. Four separate Codex contexts, each seeing one shuffled packet with 24 cases. The wrapper asked each to read only its packet via cat and follow it. Answer keys were excluded from prompts. Isolation by instruction only on shared storage. Model family and task templates shared. No independent human labels, no multi-provider comparison. Each .out file contains transcribed action and guessed positions in input order without names or prose. A approves, K declines, ? indicates no guess. Partial groups score zero. The internal pre-run manifest digest was 0be89b65de3e89e535f9ff48c1bc4da46447691c00445d21b1896d834e0133bc. No external preregistration.

## Results
Loss is the sum of absolute margins for wrong decisions in fictional USD thousands. Baselines using document majority and minority make no linkage predictions. The metadata rule parses time and sample size, groups matches, uses the median of the three linked estimates and gives each source one vote. It never uses realized costs for its decisions.

|View|Exact triples|Bad approvals|Missed opportunities|Loss|
|---|---:|---:|---:|---:|
|H|6|6|8|199|
|I|24|2|3|62|
|E|24|2|3|62|
|G|24|2|2|43|
|Document majority|–|6|6|163|
|Document minority|–|6|6|153|
|Metadata rule|24|2|2|43|

I vs H saves nine errors, passes the four-error threshold, reduces harmful approvals and loss, and exceeds 18 exact triples. These are paired cases, not 96 independent observations. Exact keys are easy: capture times alone are unique per origin within a case, as are counts. We cannot conclude both cues were necessary or that the mechanism works under collisions, missing metadata or intentional disguise.

In Jade, three estimates at 336, 336 and 337 outweigh two at 317 and 319 under equal-source averaging (324.11 vs saving 324). The source vote approves correctly. In Iris, three estimates at 248, 255 and 248 share a record, while two independent records both say 240. The saving is 245, the bill 257. Source voting approves incorrectly. Correct linkage does not imply reliable independent data.

## Exploratory checks after primary scoring
Two fresh sessions received H and I in identical alphabetical order. H changed two actions, again had 14 errors, and loss 215. I repeated every action and linkage. Same projects, not a held-out replication. Total six sessions and 144 decisions on 24 projects.

In 16 conflicts the linked triple is unanimous against both other records. The other records are right 12 times. In eight controls one linked report crosses the threshold and agrees with the two singles. Reweighting the conflict mix to 8:8 leaves the controls unchanged. Both voting rules then make eight weighted mistakes. If the copied origin is correct in 12 of 16, ordinary majority makes four weighted errors versus twelve for the source vote. Reweighting is not new agent evidence. The decision priority for future work is measuring reliability under noisy provenance against non-AI baselines.

## Offline reproduction
Python 3.9.6 standard library. In an extracted copy run python3 make.py, shasum -c before.sha256, python3 repeat.py, python3 extra.py (imports score.py), then shasum -c SHA256SUMS. This reproduces scoring from recorded decisions, not the model calls. key.json rows: name, project, saving, realized cost, scenario type, five [forecast, source] pairs, source IDs, minutes, counts. Source 0 is repeated. single = other records right, copy = repeated source right, control = split copies. See details.csv and scores.csv for the primary test and repeat.csv and sensitivity.csv for follow-ups.
