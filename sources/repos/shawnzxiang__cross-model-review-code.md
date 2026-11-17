---
repo: shawnzxiang__cross-model-review-code
url: https://github.com/shawnzxiang/cross-model-review-code
commit: 5573234ecd682dc864fdf775bbe808722d60126c
studied: 2026-11-16
files_read: [README.md, docs/RESULTS.md, docs/SCOPE.md, harness/prompts/writer_lcb.txt, harness/prompts/reviewer_lcb.txt, harness/core/pipeline.py, harness/core/cli_runner.py, experiments/configs/all_conditions.yaml]
---
Code and data for a controlled study of writer-reviewer pipelines between two coding agents (Claude Opus 4.7 and Codex GPT-5.5) on LiveCodeBench, where a reviewer statically reviews and rewrites the writer's solution without running tests.

## Items

### 1. finding: On 116 pooled LiveCodeBench tasks, static review helped a weaker writer (Codex solo 71.6% to 89.7% with Claude review, 84.5% with self-review) but not a stronger one (Claude solo 91.4%; Codex review 82.8%), at roughly double cost
file: `docs/RESULTS.md`
> | A | `B1_claude_solo` | 106/116 | 91.4% | -- | $0.226 | 86.2s | 4.04 | -- |
> | O | `B2_gpt55_solo` | 83/116 | 71.6% | -- | $0.190 | 38.5s | 3.77 | -- |
> | AO | `C1_claude_writes_gpt55_reviews` | 96/116 | 82.8% | -8.6 pp | $0.382 | 118.0s | 2.17 | 11.2% |
> | OA | `C2_gpt55_writes_claude_reviews` | 104/116 | 89.7% | +18.1 pp | $0.443 | 112.4s | 2.03 | 4.3% |
> | AA | `C3_claude_writes_claude_reviews` | 106/116 | 91.4% | +0.0 pp | $0.389 | 135.8s | 2.35 | 2.6% |
> | OO | `C4_gpt55_writes_gpt55_reviews` | 98/116 | 84.5% | +12.9 pp | $0.312 | 67.9s | 2.71 | 5.2% |
file: `docs/SCOPE.md`
> - The direct AO versus OA contrast does **not** survive multiplicity correction on the
>   pooled 116-task complete case (`p_BH = .1444`). The two cross-model orderings are
>   not shown to be statistically separable as standalone conditions on this sample.
limits: one model pair and one version each (Claude Opus 4.7, Codex GPT-5.5); one fixed writer and reviewer prompt; high reasoning effort; single static review pass that must emit a replacement program, no reviewer tools; self-contained single-file Python tasks scored by hidden tests; complete-case analysis of 116 of 137 attempted tasks; AO vs OA not significant after BH correction (p_BH = .1444); conditions are independently sampled pipelines, not the effect of review on a fixed draft.

### 2. finding: Counting invalid outputs as failures reorders the ranking: on the 82-task hard slice Claude solo drops to 67.1% (17 invalid) while Codex-writes/Claude-reviews leads at 75.6%
file: `docs/RESULTS.md`
> The frozen hard run attempted 82 tasks.
file: `docs/RESULTS.md`
> | A | `B1_claude_solo` | 65 | 55 | 17 | 67.1% | 79.3% |
> | O | `B2_gpt55_solo` | 78 | 44 | 4 | 53.7% | 95.1% |
> | AO | `C1_claude_writes_gpt55_reviews` | 67 | 48 | 15 | 58.5% | 81.7% |
> | OA | `C2_gpt55_writes_claude_reviews` | 76 | 62 | 6 | 75.6% | 92.7% |
file: `docs/RESULTS.md`
> Reliability-inclusive analysis changes the deployment ranking on this slice: Codex
> output reviewed by Claude has the strongest overall success rate, while Codex
> self-review has the strongest validity rate among reviewed conditions.
limits: hard slice only (82 attempted tasks); invalid includes CLI errors, timeouts, parse failures, budget failures, or empty final artifacts; same model/prompt/effort boundary as the pooled result.

### 3. idea: Comparing a reviewed pipeline against a separately sampled solo run confounds writer sampling variance with the review step; to attribute an effect to the reviewer, score the exact draft the reviewer received and count before/after transitions on that fixed candidate
file: `docs/SCOPE.md`
> It is **not** an estimate of what a reviewer does to
> a given draft: the reviewed arm and the solo arm each sampled their own writer output,
> and those drafts are almost never the same program.
file: `docs/SCOPE.md`
> - **reviewer fix**: the draft failed, the post-review program passed;
> - **reviewer regression**: the draft passed, the post-review program failed;
> - kept-pass and kept-fail for the unchanged outcomes.

### 4. idea: A review step that must rewrite the artifact can make good drafts worse, with nothing keeping the draft; findings-only review adjudicated by the owner is a different intervention whose effect cannot be inferred from rewrite-review results
file: `docs/SCOPE.md`
> - **Review intervention**: a single static pass in which the reviewer must emit a
>   replacement program. It cannot report findings for a human to accept or reject, and
>   nothing preserves the draft when the reviewer's rewrite is worse.
file: `docs/SCOPE.md`
> A review pass that reports findings for an owner to adjudicate is a different
> intervention from one that silently replaces the draft, and the direction of its
> effect is not predicted by this study.

### 5. technique: Agent-eval harness retries incomplete tasks up to 4 attempts, re-runs a timed-out turn once with doubled timeout, enforces a per-task USD budget, and hashes every prompt into the run record
file: `harness/core/pipeline.py`
> per_task_budget_usd: float = 10.0,
> max_task_attempts: int = 4,
file: `harness/core/pipeline.py`
> timeout_s=runner.timeout_s * 2,
file: `harness/core/pipeline.py`
> if record.total_cost_usd > self.per_task_budget_usd:
> record.budget_exceeded = True
file: `harness/core/pipeline.py`
> record.writer_prompt_sha256 = _sha256(prompt)
