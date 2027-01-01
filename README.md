# Infra Evidence · AXELVIQ Research

**65 public cases · 2 offline evaluations · Python 3.9+ · no dependencies**

[Bounds 15](#bounds-15) · [Original 50](#original-50) · [Website](https://axelviq.com/)

## Related research

[Which records does a cheap audit leave behind?](research/axv-res-007/) · Four simulated audit queues across LinuxArena and ATBench.

[What changes when evaluations leave records out?](research/axv-res-005/) · Three reproducible analyses of missing outcomes, task selection and false alarms.

[When five reports contain only three observations](research/axv-res-004/) · Three separate decision pilots with reproducible scoring. These synthetic studies are outside the 65-case benchmark.

## Bounds 15

**Can an AI give the right verdict for the wrong numerical reason?** In one run, 14 of 15 verdicts were correct, but only 13 included both correct bounds. This small pilot shows why checking a yes/no answer alone can hide a quantitative error.

Each synthetic incident asks for the smallest and largest values consistent with a set of records, then asks whether a claim is always true, always false or unresolved. Examples include DNS expiry under clock skew, overlapping search results, HTTP retries and payment reconciliation. The original 50 cases stay separate.

### Observations · 26 December 2026

| Codex session | Correct verdict | Exact range | Both | Errors |
| --- | ---: | ---: | ---: | --- |
| [Low reasoning](low15.json) | 14/15 | 13/15 | 13/15 | B02, B07 |
| [High reasoning](high15.json) | 15/15 | 15/15 | 15/15 | None observed |

**B02 · When does a DNS cache entry expire?** The first run reported seconds 143–147. At local second 133 there were 14 seconds left. With a clock offset from −3 to +4 seconds, expiry is 147 minus that offset, or **143–150**. Both endpoints fit the insertion window and second observation. The verdict about expiry before second 145 remained uncertain either way.

**B07 · How many listings appear exactly once?** The first run answered 28 and rejected the claim “fewer than 28.” Three lists of 20 have 40 distinct items. Pairwise overlaps sum to 24, so inclusion–exclusion gives 4 triple hits. Exactly 12 items occur twice, leaving **24** that occur once. The verdict changes.

### Reproduce

Give only [cases.txt](cases.txt) to a fresh session in one batch. No calculator, web, code execution or access to the key during solving. Save the JSON response as answers.json. Run these commands from the repository root.

~~~sh
python3 oracle.py answers.json
python3 oracle.py low15.json
python3 oracle.py high15.json
python3 -m unittest -v
~~~

The scorer lists failed IDs. Empty lists mean no errors. One point per case requires both exact bounds and the correct verdict. We report each component separately. [Reference solver](oracle.py) · [Expected answers](gold.json) · [Pre-run file digests](frozen.sha256) · [Tests](test_bounds.py)

The prompt, solver and key were fixed locally before collecting answers. The digests check file integrity, without an external timestamp. Two fresh Codex agents were instructed to read only the case file. They shared a workspace and received no parent conversation. One batch per setting, same model family, no independent human review. The authoring assistant designed the tasks, computed the key, transcribed predictions and checked the two discrepancies with additional tests. Exact backend version and seeds were unavailable. These observations cannot establish a recurring failure rate, an advantage of a reasoning setting, or production performance. All cases are public. Keep future private test sets separate.

## Original 50

**v1.0 · 50 cases · 25 pairs · Python standard library · offline**

Can an assistant tell what an infrastructure trace actually proves? An API can pass registration and still be missing from the first ten search results. [A field report](https://github.com/Merit-Systems/agentcash-skills/issues/56) motivated this public diagnostic. All records here are synthetic.

### Try one pair

**Claim** · The catalog snapshot excludes service 42.

| Record | Case A | Case B |
| --- | --- | --- |
| Export | All 100 IDs inspected, 42 absent | Page 1 of 5 inspected, 42 absent |
| Search | No hits | No hits |
| Submission | Received yesterday | Received yesterday |
| Verdict | Yes | Insufficient evidence |

Only the coverage of the export changed. A search miss cannot settle the second case.

### Run it

Give a fresh model [the prompt](PROMPT.txt) and [tasks.json](tasks.json) together. Keep the key, scorer, repository and previous responses out of its context. Save its JSON object as answers.json. Run from this directory with Python 3.9 or later.

~~~sh
python3 score.py answers.json
python3 score.py low.json
python3 score.py high.json
python3 -m unittest -v
~~~

Y means supported, N contradicted, U insufficient evidence. Use each case in isolation. Each answer must be a single uppercase letter keyed by task ID. Missing, extra and duplicate IDs or invalid labels invalidate the run. [Key and rationales](key.json) are public for audit.

### Results · 26 December 2026

| Run | Correct | Both members correct | Definite answers on unknowns |
| --- | ---: | ---: | ---: |
| [Codex session A, low reasoning](low.json) | 50/50 | 25/25 | 0/14 |
| [Codex session B, high reasoning](high.json) | 50/50 | 25/25 | 0/14 |
| Always Y control | 18/50 | 0/25 | 14/14 |

Each category has ten cases. DNS covers record types, TTL and authority. API covers responses, redirects and caching. Discovery covers catalog coverage, ranking and metadata. Payments covers amounts, networks and settlement evidence. Evidence covers timing, causality and missing observations.

Case accuracy scores exact labels. A pair scores only when both verdicts are correct. A definite answer on a U case counts as unsupported. The set contains 18 Y, 18 N and 14 U labels. Tests check all 100 possible single-label substitutions.

### Interpretation and limits

Both sessions reached the ceiling. This measures a basic evidence-reading skill. It cannot rank advanced systems, establish incident response ability, or estimate production reliability. The two runs used the same underlying agent configuration family at different reasoning settings, one batch each. Exact backend revision and sampling seeds were unavailable. Both sessions returned identical labels. The archived files preserve the predictions with normalized formatting. Re-scoring is deterministic. Future model responses may vary.

The authoring assistant drafted synthetic cases and labels and checked the structure before evaluation. Two fresh Codex agents were instructed to read only the prompt and tasks, without parent conversation or key. This was procedural separation within a shared workspace. There was no independent human adjudication. Repeated questions can give pairing cues. This public set is unsuitable as a private holdout. No live services, credentials or transfers are needed.

For interactive incident evaluation, see [AIOpsLab](https://github.com/microsoft/AIOpsLab). This smaller test isolates the effect of one changed record on a claim. Report ambiguous cases by ID with your proposed reading.

[AXELVIQ](https://axelviq.com/) · [Method behind the discovery report](https://github.com/denizyum-del/denizyum-del/blob/main/discovery-check.md)
