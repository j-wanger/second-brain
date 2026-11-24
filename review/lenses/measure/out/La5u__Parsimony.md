---
repo: La5u__Parsimony
lens: measure
docs_read: [examples/livecodebench-pilot/README.md, examples/polybench-python/README.md, examples/polybench-python/stability.md, examples/ranking-diagnostics/polybench-python.md]
---
## Items

### finding: On 113 SWE-PolyBench Verified Python tasks, code footprint versus peers on the same solved tasks ranged from 0.65× (0.56–0.86×) for GPT-5.6 Sol in Slingshot to 1.18× (1.08–1.33×) for Opus 5.5 in Jitto Build.
file: `examples/polybench-python/README.md`
> [SWE-PolyBench](https://amazon-science.github.io/SWE-PolyBench/) Verified has 382 issue-fix tasks in Java, JavaScript, TypeScript and Python. This board measures the **113 Python tasks**, one attempt per task, from five public submissions.
file: `examples/polybench-python/README.md`
> | 1 | GPT-5.6 Sol · Slingshot 3.4.0 | 0.65× | 0.56–0.86× | 60 | +37.4 | +39.2 | 56.6% | 64/64 |
file: `examples/polybench-python/README.md`
> | 5 | Claude Opus 5.5 (high) · Jitto Build (Claude Code) | 1.18× | 1.08–1.33× | 67 | +40.9 | +41.8 | 85.8% | 97/97 |
file: `examples/polybench-python/README.md`
> **This compares model + agent setups, not models alone:** each model ran in its submitter's own agent. Model names and pass/fail are the submitters' reports (the SWE-PolyBench evaluator's `<id>_result.json` `resolved` flag), not rechecked here.
file: `examples/polybench-python/README.md`
> As on the website: a model's net units added on the tasks it solved, divided by what the other ranked models added on those same tasks (0.8× = 20% less code). Only tasks solved by at least 3 other models count (*Tasks*); there is no 95% range below 5 tasks. This ranks the smallest measured footprint, not the best coding model. With five configurations each ratio is against only four peers, so ranks are rough.
limits: five model+agent configurations, one attempt per task; four of five are open, unmerged submission PRs; pass/fail not rechecked; authors say ranks are rough with only four peers and that low footprint is not better coding quality; the Jitto Build ratio partly reflects copying the reference fix (next item).

### finding: A submitter's own audit found 129 of 294 resolved SWE-PolyBench patches (43.9%) near-verbatim copies of the reference fix; counting them unresolved drops the score to 165/382. Another reports 57 of 274 recalled (floor 217/382).
file: `examples/polybench-python/README.md`
> - **Jitto Build (Opus 5.5)** says in its own README that **129 of its 294 resolved patches (43.9%) are near-verbatim copies of the reference fix** (difflib ratio ≥ 0.8 over changed non-test lines; 13 exact matches), and that its score would be 165/382 if all of them were counted unresolved. It reports no leak of the fixes it could find (no network, history cut to the base commit), but cannot rule out training-data memorisation. Its small footprint ratio partly reflects writing the maintainers' fix.
file: `examples/polybench-python/README.md`
> - **AiWork.Code (Opus 5.5)** withdrew three patches after its own leakage audit (`google__guava-3971`, `google__guava-5696`, `keras-team__keras-19915`): the evaluator had resolved them, but the submitted patch is empty and they count as unresolved. Of these, `keras-team__keras-19915` is in this population and is recorded with `source_disposition: withdrawn_after_leakage_audit`, outcome `no_generation`, no footprint. Two Python tasks never ran (`huggingface__transformers-13989`, `keras-team__keras-19838`, `source_disposition: never_ran`). The submitter also reports that 57 of its 274 resolved instances show direct evidence of recalling the upstream fix (floor 217/382).
limits: submitters' self-reported audits relayed by Parsimony, not re-verified; similarity threshold difflib ratio ≥ 0.8; memorisation vs leakage not distinguished; all 382 tasks across four languages.

### finding: The five-configuration PolyBench footprint score ranking did not separate: 0 of 4 adjacent pairs were statistically separated, the top two had P(top) 0.55 and 0.43, and dropping huggingface/transformers (72 tasks) reordered ranks 3–5.
file: `examples/polybench-python/stability.md`
> - **Stable under every variation and statistically separated** (0 of 4 adjacent pairs): none.
file: `examples/polybench-python/stability.md`
> | 1 | polybench-deepseek-v4-flash-mobile-coder-1.2.4 | 37.6 | 30.3–44.1 | 36.7–38.4 | 1–2 | 1.0–4.0 | 0.55 |
> | 2 | polybench-claude-opus-5.5-jitto-build | 37.0 | 30.9–42.2 | 36.3–37.8 | 1–2 | 1.0–3.0 | 0.43 |
file: `examples/polybench-python/stability.md`
> | huggingface/transformers (72) | polybench-gpt-5.6-sol-slingshot-3.4.0 3→5, polybench-claude-opus-5.5-aiwork-code 4→3, polybench-claude-opus-4.8-hmigbot 5→4 |
limits: "Analysis, not a score release"; 113 tasks, paired task bootstrap 2000 draws, seed 42; conditional on this cohort, and the panel is built from the same models it ranks.

### finding: The composite score mixes correctness and footprint: GPT-5.6 Sol (Slingshot) ranks first (59.7) on the 43 tasks every model solved but last (12.6) on the 70 tasks solved by fewer.
file: `examples/polybench-python/stability.md`
> Difficulty strata. On tasks every model solved the score is pure footprint; on the rest it mixes correctness and footprint.
file: `examples/polybench-python/stability.md`
> | Model | All tasks (113) | Solved by every model (43) | Solved by fewer (70) |
file: `examples/polybench-python/stability.md`
> | polybench-gpt-5.6-sol-slingshot-3.4.0 | 30.5 (3) | 59.7 (1) | 12.6 (5) |
limits: five configurations, 113 tasks; authors say difficulty strata "answer a different question and are not counted as variations".
