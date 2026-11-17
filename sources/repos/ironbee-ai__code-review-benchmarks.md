---
repo: ironbee-ai__code-review-benchmarks
url: https://github.com/ironbee-ai/code-review-benchmarks
commit: d7300e86b568dad527f501f50510ab5bdbff3bb5
studied: 2026-11-16
files_read: [README.md, docs/METHODOLOGY.md, docs/LESSONS.md, reports/README.md, reports/full-r123/report.md, reports/full-r123/blog_numbers.txt, results/calibration/summary.json, results/fp_audit/merged.json, configs/runs.yaml, configs/judges.yaml, configs/prompts/review_system.md, crbench/vote.py, crbench/judge_proxy.py, crbench/runner.py, crbench/prompt.py, crbench/config.py, crbench/judge.py, crbench/check.py]
---
A harness that benchmarks raw LLMs as single-call pull request reviewers (no tools) on Martian's Code Review Bench offline set (50 PRs, 173 golden comments), scored by a cross-family panel of three LLM judges, with every reply, verdict and cost published.

## Items

### 1. finding: Raising reasoning effort to the highest level raised recall significantly for 13 of 18 models but cut precision significantly for 11, mostly by producing more findings
file: `reports/full-r123/blog_numbers.txt`
> highest level: recall up significantly for 13: Grok +4.4, Gemini +5.1, DeepSeek Flash +6.3, Opus 5 +6.5, Haiku +7.0, Muse Spark +7.0, Opus 5.5 +7.8, GLM +8.2, Qwen +9.3, Sol +9.7, Luna +10.3, Terra +11.2, Sonnet 5 +24.3; not significantly for 5: MiniMax -3.0, Muse Wonder +0.4, DeepSeek +3.4, Sonnet 5.5 +3.8, Kimi +4.6
> highest level: precision down significantly for 11: Luna -13.5, Sol -13.4, Grok -13.2, Opus 5.5 -13.0, Sonnet 5.5 -11.1, Muse Spark -10.7, Opus 5 -9.3, Qwen -8.2, Terra -7.8, Muse Wonder -7.0, Kimi -6.1; the others: DeepSeek Flash -1.0, DeepSeek -0.3, MiniMax -0.2, Haiku +0.3, Gemini +0.6, GLM +2.5, Sonnet 5 +2.7
file: `reports/full-r123/blog_numbers.txt`
> models with more than one level: 18; significant gain: ['Haiku', 'Sonnet 5', 'DeepSeek Flash', 'Gemini', 'GLM', 'Terra', 'Luna', 'Sol']; borderline: []
> highest vs low: cost x1.1 to x3.5; time x1.1 to x18.1
limits: 50 PRs, three passes pooled; paired bootstrap over PRs (4,000 draws, seed 7); LLM judges; PRs public so possibly in training data; one prompt for all models; "significant gain" refers to F2 for 8 models.

### 2. finding: More findings per PR trade precision for recall: configurations under 3.5 findings averaged precision 49.7 and recall 43.1; over 6.5 findings, precision 27.9 and recall 70.0
file: `reports/full-r123/blog_numbers.txt`
> findings < 3.5: 9 configurations, mean precision 49.7, mean recall 43.1: Gemini low, Gemini default, Sol default, Luna xhigh, Sol low, Terra default, Terra low, Luna default, Luna low
> findings > 6.5: 12 configurations, mean precision 27.9, mean recall 70.0: Sonnet 5.5 xhigh, Opus 5.5 xhigh, Opus 5 xhigh, Grok xhigh, Opus 5 default, Qwen default, Qwen xhigh, Haiku default, Haiku xhigh, MiniMax low, Haiku low, Mistral no reasoning
limits: 52 configurations on 50 PRs; precision is a lower bound because the golden list does not hold every real issue (README Known limits).

### 3. finding: A single raw-model call at low effort (Sonnet 5.5 low, F2 64.4, $0.142/PR, 9 s median) ranked above every one of 21 commercial review tools judged by the same panel (best tool Cubic v2, F2 62.2)
file: `README.md`
> | Claude Sonnet 5.5 | low | 1 | 46.0 | 71.5 | 56.0 | **64.4** | 0.142 | 9 s |
file: `README.md`
> The 21 review tools of the benchmark's public leaderboard, judged by the same panel, are ranked with the models in
file: `reports/full-r123/blog_numbers.txt`
> 1 | Sonnet 5.5 low | raw model | 46.0 | 71.5 | 56.0 | 64.4
> 2 | Cubic v2 | review tool | 58.1 | 63.3 | 60.6 | 62.2
file: `reports/full-r123/blog_numbers.txt`
> Claude Code (CLI) | 2026-03 | 3.5 | 39.8 | 41.8 | 40.7 | **41.4** | 33.2-49.6 | 5 | 47.7
file: `docs/METHODOLOGY.md`
> The benchmark turns each tool's review comments into findings with its default judge,
> Claude Opus 4.5; for 20 tools those published findings were used.
limits: tools' reviews judged once (from the benchmark's published findings, dated 2026-01 to 2026-08), models three passes; Sonnet 5.5 low and Cubic v2 sit in the same tie group (group 1), so the order is not significant; the authors build a competing product (ironbee.ai).

### 4. finding: Across three identical passes a configuration's F2 moved by a median of 2.6 points and at most 7.5; re-judging the same reviews from scratch moved F2 by 0 to 1.6 points
file: `docs/LESSONS.md`
> - **Run it more than once.** Across three passes with nothing changed, a configuration's F2 moved by a median of 2.6
>   points and at most 7.5. One run of 50 pull requests ranks configurations less reliably than its decimals suggest;
>   report groups, not ranks.
file: `docs/LESSONS.md`
> - **Judging is noise too.** Three configurations judged twice from scratch, same reviews, moved by 0 to 1.6 points of
>   F2. Part of what looks like run-to-run variation is the judges'.
file: `reports/full-r123/blog_numbers.txt`
> configurations 52; |change| median 1.2, max 7.5; significant ['claude-opus-5/xhigh', 'deepseek-v4-pro/default', 'gpt-5.6-terra/xhigh', 'kimi-k3/xhigh', 'muse-spark-1.3/low', 'muse-wonder/low']
limits: 52 configurations, 3 passes; the re-judging check covers 3 configurations; 50 PRs.

### 5. finding: A neutral review prompt (no issue-type list) against the task-tuned prompt changed F2 by -4.3, -4.5, -0.4 and +6.4 on the four best configurations: prompt effect is model-specific
file: `reports/full-r123/blog_numbers.txt`
> Sonnet 5.5 low: neutral 60.1; pass 1 63.5 (neutral -3.4 [-9.3,+2.3]); pass 2 65.1 (neutral -5.0 [-10.4,+0.1]); pass 3 64.5 (neutral -4.4 [-10.0,+1.1]); pooled 64.4 (neutral -4.3 [-9.0,+0.1])
> Muse Spark low: neutral 55.2; pass 1 62.9 (neutral -7.6 [-12.4,-2.6]); pass 2 60.9 (neutral -5.6 [-10.6,-0.7]); pass 3 55.4 (neutral -0.1 [-5.7,+6.0]); pooled 59.7 (neutral -4.5 [-8.4,-0.3])
> Opus 5.5 default: neutral 68.2; pass 1 62.6 (neutral +5.7 [+0.9,+10.6]); pass 2 61.2 (neutral +7.0 [+1.6,+12.8]); pass 3 61.8 (neutral +6.4 [+1.5,+11.4]); pooled 61.9 (neutral +6.4 [+1.7,+11.3])
> Grok low: neutral 61.5; pass 1 62.1 (neutral -0.6 [-5.1,+4.1]); pass 2 59.2 (neutral +2.3 [-1.4,+6.0]); pass 3 64.3 (neutral -2.8 [-7.6,+2.3]); pooled 61.9 (neutral -0.4 [-4.1,+3.4])
limits: neutral prompt run once (one pass) on four configurations chosen from the first pass; paired bootstrap over PRs, 4,000 draws.

### 6. finding: Models are complementary: the union of 19 models at their best level found nearly all 158 core goldens, and the three cheapest configurations together beat the best single one
file: `reports/full-r123/blog_numbers.txt`
> complementarity (19 models at their best level, 158 core goldens, averaged over repeats): union 151.33333333333334, found by all in every repeat 14, by none in every repeat 4
file: `reports/full-r123/blog_numbers.txt`
> best single {'config': 'claude-opus-5/low', 'core_found': 115.66666666666667}; three cheapest {'configs': ['gpt-6-luna/xhigh', 'claude-haiku-5.5/default', 'deepseek-v4.1-flash/default'], 'core_found': 123.33333333333333}
limits: recall only (union of findings, precision of the union not reported); averaged over 3 repeats; 50 PRs.

### 7. finding: The cross-family judge panel agreed closely (Fleiss' kappa median 0.94, lowest 0.85) and matched the benchmark's own GPT-5.2 judge within one F2 point on three tools
file: `reports/full-r123/blog_numbers.txt`
> kappa median 0.94, lowest 0.85
> panel verdicts on findings: {'matches_golden': 15014, 'false_positive': 28908, 'unresolved': 580} (unresolved 1.3%)
file: `docs/METHODOLOGY.md`
> - **Calibration** (`scripts/calibrate.py`, `results/calibration/`): the findings the benchmark's GPT-5.2 judge extracted
>   for three tools, judged by our panel; F2 within one point of the benchmark's own verdicts.
limits: calibration on 3 tools; agreement between LLM judges is not ground truth; a false-positive audit of 48 findings checked against code shows precision is a lower bound.

### 8. technique: Judge panel drawn from outside the contestant's model family (first three in pool order), with a 2-of-3 majority vote; findings the judges split on count neither way
file: `crbench/config.py`
> def judges_for(family: str, pool: JudgePool) -> list[Judge]:
>     """The first `per_candidate` judges whose family is not the contestant's, in pool order."""
>     picked = [j for j in pool.pool if j.family != family][: pool.per_candidate]
file: `crbench/vote.py`
> """The vote: a golden comment is a true positive when at least two of the three judges matched it; a candidate is a
> false positive when at least two left it unmatched.
file: `crbench/vote.py`
>         majority = (len(judges) // 2) + 1

### 9. technique: A local proxy between the eval steps and judge APIs repairs judge replies without changing verdicts: takes the last JSON object when prose precedes it, and retypes string "false"/"0.9" values
file: `crbench/judge_proxy.py`
> def _retype(verdict: dict) -> bool:
>     """A verdict with "confidence": "0.9" crashes the benchmark's step (a string compared with a number; Grok 4.7 at low
>     effort, 2026-10-18), and one with "match": "false" would count as a match ("false" is truthy). Both are given the
>     types the step expects; the verdict stays the judge's own. Returns whether anything changed."""
file: `crbench/judge_proxy.py`
>     try:
>         obj = _step_parse(content or "")
>     except ValueError:
>         obj = last_json_object(content or "")
file: `crbench/judge_proxy.py`
> def in_flight_refusal(status: int, payload: bytes) -> bool:
>     """OpenRouter's 402 for a balance that covers the account but not the requests in flight (it reserves each one's

### 10. technique: Unparseable model replies are re-asked up to 2 times; a finished reply with broken JSON keeps every complete finding, but a reply cut at the output cap counts as an empty review
file: `configs/runs.yaml`
> parse_retries: 2                # a reply that is not the JSON asked for (or cut at the output cap) is asked again, at most twice (2026-10-17, was once)
file: `crbench/runner.py`
>     """A run's outcome from its calls. Still not the JSON after the last attempt: a reply that finished keeps every
>     complete finding it wrote; a reply cut at the output cap is an unfinished review and stays empty."""
>     if findings is None and last is not None and last.finish_reason not in CUT:
>         findings = salvage_findings(last.text)
file: `docs/LESSONS.md`
> - **Replies break.** 121 of the 7,980 reviews needed a second call because the reply was not the JSON asked for.

### 11. technique: Prompt context budget for a PR: files over 60000 chars shown as diff only; full contents capped at 500000 chars total, smallest files admitted first; patches over 40000 chars cut with a marker
file: `configs/runs.yaml`
>   file_chars_max: 60000         # a changed file longer than this is shown as its patch only
>   files_chars_budget: 500000    # total characters of full file contents per prompt; the largest files drop to patch-only first
>   patch_chars_max: 40000        # a patch longer than this is cut, with a marker
file: `crbench/prompt.py`
>     full_ok = [f for f in files if f.get("content") is not None and len(f["content"]) <= prompting.file_chars_max]
>     full_ok.sort(key=lambda f: len(f["content"]))
file: `crbench/prompt.py`
>             parts.append("Full content at the head (line numbers on the left):")

### 12. technique: Resumable eval runs keyed on provenance: a stored run is redone when its prompt hash, parameters or provider pin differ, never mixed into results
file: `crbench/runner.py`
> def _needs_run(path: Path, force: bool, prompt_sha: str, params: dict, provider_pin: dict | None) -> bool:
>     """A run is made again when forced, when it has no reply, or when it was made with another prompt, other
>     parameters or another provider pin."""
file: `crbench/runner.py`
>     return ((rec.get("prompt") or {}).get("sha") != prompt_sha or rec.get("params") != params
>             or rec.get("provider_pin") != provider_pin)

### 13. technique: Pin the serving provider with fallbacks off, because the same open model behaved differently across hosts (one mapped low to high; others emitted 30,000 to 42,000 output tokens)
file: `configs/judges.yaml`
>     params: { reasoning: { effort: low }, provider: { order: [google-ai-studio], allow_fallbacks: false } }
file: `docs/LESSONS.md`
> - **Pin the provider.** The same open model behaves differently on different hosts. DeepSeek V4 Pro on one host cut
>   long generations with an error and mapped `low` to `high`; another ran it with thinking off when no effort was sent;
>   others answered 30,000 to 42,000 output tokens on the same pull request.

### 14. finding: A pipeline step silently fell back to "no duplicates" for hundreds of reviews during judge-call failure storms; the exit status showed nothing, and repairing the groups changed no scores
file: `docs/LESSONS.md`
> - **The dedup step falls back quietly.** The benchmark's duplicate-grouping step, after three failed attempts on a
>   review, records "no duplicates" and moves on. Twice, judge calls failed in bulk (a credit refusal storm, an upstream
>   rate limit), and the step saved all-singleton groups for hundreds of reviews. Nothing in its exit status says so.
file: `docs/LESSONS.md`
>   duplicates from counting as false positives, so a fallback can only lower precision. Both times the repaired
>   groups made no difference to the scores: no duplicates at all in one case, four in the other, all among findings
>   that matched nothing.
limits: two incidents; the detection check is described in docs, not located in the code read.

### 15. finding: Some models cannot stop thinking: Mistral Large 4 with reasoning on spent its whole 65,536-token budget on every real PR tried; one review looped to 538 findings, 359 with the same title
file: `docs/LESSONS.md`
> - **Some models cannot stop thinking.** Mistral Large 4 with reasoning on spent its whole 65,536-token budget thinking
>   on every real pull request tried; Claude Haiku 5.5 at its highest level did the same on one pull request, seven
>   calls in a row, in two passes, and finished it in one call in the third. Give runs a hard output cap and a time
>   limit, and record a review that never finishes as empty rather than retrying forever.
file: `docs/LESSONS.md`
> - **Models loop.** One review wrote 538 findings, 359 with the same title. Expect outliers that stress every later
>   step, judging cost included (judging grows with findings times goldens).
limits: anecdotal observations from the runs; number of Mistral PRs tried not stated.

### 16. finding: Claude's tokenizer counts the same prompt as about 1.6 times as many tokens as GPT's, so token counts are not comparable across vendors
file: `docs/LESSONS.md`
> - **Tokens are not tokens.** Claude's tokenizer counts the same prompt as about 1.6 times as many tokens as GPT's.
limits: none stated (models and versions not named in the sentence).

### 17. idea: Report LLM-benchmark results as statistical tie groups from a paired bootstrap over tasks, not as ranks, because single runs and judges both add noise
file: `docs/METHODOLOGY.md`
> A configuration stays in its group unless the group's leader is better in at least 97.5% of draws; inside a group, the
> order is not significant.
file: `reports/README.md`
> `analysis.json` resamples pull
> requests with their passes kept together, which is the honest unit when the same pull request is reviewed three
> times; its intervals are wider

### 18. idea: Audit what each pipeline step silently drops or defaults on failure, and verify completeness (every judge, every item) after each pass, since steps can fail without signalling it
file: `docs/LESSONS.md`
> - **Check what a step dropped.** The benchmark's matching step gives a review 30 minutes and drops it if it takes
>   longer. One review with 538 findings needed 36 minutes of the slowest judge; the lanes allow 90. `crbench check`
>   verifies that every configuration has a verdict from every judge on every pull request.
