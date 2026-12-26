# Infra Evidence · AXELVIQ Research

**v1.0 · 50 cases · 25 pairs · Python standard library · offline**

Can an assistant tell what an infrastructure trace actually proves? An API can pass registration and still be missing from the first ten search results. [A field report](https://github.com/Merit-Systems/agentcash-skills/issues/56) motivated this public diagnostic. All records here are synthetic.

## Try one pair

**Claim** · The catalog snapshot excludes service 42.

| Record | Case A | Case B |
| --- | --- | --- |
| Export | All 100 IDs inspected, 42 absent | Page 1 of 5 inspected, 42 absent |
| Search | No hits | No hits |
| Submission | Received yesterday | Received yesterday |
| Verdict | Yes | Insufficient evidence |

Only the coverage of the export changed. A search miss cannot settle the second case.

## Run it

Give a fresh model [the prompt](PROMPT.txt) and [tasks.json](tasks.json) together. Keep the key, scorer, repository and previous responses out of its context. Save its JSON object as answers.json. Run from this directory with Python 3.9 or later.

~~~sh
python3 score.py answers.json
python3 score.py low.json
python3 score.py high.json
python3 -m unittest -v
~~~

Y means supported, N contradicted, U insufficient evidence. Use each case in isolation. Each answer must be a single uppercase letter keyed by task ID. Missing, extra and duplicate IDs or invalid labels invalidate the run. [Key and rationales](key.json) are public for audit.

## Results · 26 December 2026

| Run | Correct | Both members correct | Definite answers on unknowns |
| --- | ---: | ---: | ---: |
| [Codex session A, low reasoning](low.json) | 50/50 | 25/25 | 0/14 |
| [Codex session B, high reasoning](high.json) | 50/50 | 25/25 | 0/14 |
| Always Y control | 18/50 | 0/25 | 14/14 |

Each category has ten cases. DNS covers record types, TTL and authority. API covers responses, redirects and caching. Discovery covers catalog coverage, ranking and metadata. Payments covers amounts, networks and settlement evidence. Evidence covers timing, causality and missing observations.

Case accuracy scores exact labels. A pair scores only when both verdicts are correct. A definite answer on a U case counts as unsupported. The set contains 18 Y, 18 N and 14 U labels. Tests check all 100 possible single-label substitutions.

## Interpretation and limits

Both sessions reached the ceiling. This measures a basic evidence-reading skill. It cannot rank advanced systems, establish incident response ability, or estimate production reliability. The two runs used the same underlying agent configuration family at different reasoning settings, one batch each. Exact backend revision and sampling seeds were unavailable. Both sessions returned identical labels. The archived files preserve the predictions with normalized formatting. Re-scoring is deterministic. Future model responses may vary.

The authoring assistant drafted synthetic cases and labels and checked the structure before evaluation. Two fresh Codex agents were instructed to read only the prompt and tasks, without parent conversation or key. This was procedural separation within a shared workspace. There was no independent human adjudication. Repeated questions can give pairing cues. This public set is unsuitable as a private holdout. No live services, credentials or transfers are needed.

For interactive incident evaluation, see [AIOpsLab](https://github.com/microsoft/AIOpsLab). This smaller test isolates the effect of one changed record on a claim. Report ambiguous cases by ID with your proposed reading.

[AXELVIQ](https://axelviq.com/) · [Method behind the discovery report](https://github.com/denizyum-del/denizyum-del/blob/main/discovery-check.md)
