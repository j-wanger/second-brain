---
repo: stanford-iris-lab__meta-harness
url: https://github.com/stanford-iris-lab/meta-harness
commit: 8123ccabe2b19fa1123090b2e5f1bacc20963ce8
studied: 2026-11-16
files_read: [README.md, ONBOARDING.md, reference_examples/text_classification/README.md, reference_examples/text_classification/meta_harness.py, reference_examples/text_classification/.claude/skills/meta-harness/SKILL.md, reference_examples/terminal_bench_2/README.md, reference_examples/terminal_bench_2/.claude/skills/meta-harness-terminal-bench-2/SKILL.md, reference_examples/terminal_bench_2/meta_harness.py, reference_examples/terminal_bench_2/agents/baseline_kira.py, reference_examples/terminal_bench_2/anthropic_caching.py, experimental/harbor_meta_harness/README.md, experimental/harbor_meta_harness/controller.py]
---
Meta-Harness is a framework for automated search over the code around a fixed model (what it stores, retrieves and shows): a coding agent (Claude Code) proposes new harness candidates from prior candidates, scores and traces, and an outer loop benchmarks them. It ships two paper reference experiments (text-classification memory systems, Terminal-Bench 2 scaffolds) and a Harbor pilot.

## Items

### 1. idea: Optimize the harness, not the model: give a strong coding agent filesystem access to all prior candidate code, scores and full execution traces, and keep final test data outside its workspace.
file: `ONBOARDING.md`
> Meta-Harness searches over executable code around a fixed base model.
> Use a strong coding agent as the optimizer.
> Give it filesystem access to all search artifacts, including prior candidate code, scores, and full execution traces.
> Keep final test data and results outside its accessible workspace.

### 2. technique: Outer loop separates proposing from scoring: the proposer agent only reads history files and writes candidate files plus pending_eval.json; the loop import-checks, benchmarks on validation, and appends one hypothesis-tagged row per candidate to evolution_summary.jsonl.
file: `reference_examples/text_classification/.claude/skills/meta-harness/SKILL.md`
> **You do NOT run benchmarks.** You analyze results + prediction traces, prototype changes, and implement new systems. The outer loop (`meta_harness.py`) handles benchmarking separately.
file: `reference_examples/text_classification/meta_harness.py`
> def update_evolution_summary(
file: `reference_examples/text_classification/meta_harness.py`
>                 "hypothesis": c.get("hypothesis", ""),
>                 "delta": round(avg_val - best_val, 1) if best_val else None,

### 3. technique: Test-set finalization is a one-way lock: evolution uses validation only, the explicit --test step evaluates baselines and frontier once, and a finalized run refuses further evolution under the same run name.
file: `reference_examples/text_classification/meta_harness.py`
> def finalize_run(baselines, datasets, model_short):
>     """Evaluate test once, after freezing this run against further evolution."""
file: `reference_examples/text_classification/meta_harness.py`
>             f"ERROR: run '{run_name}' is finalized; use a new --run-name to continue evolution"
file: `reference_examples/text_classification/README.md`
> The test
> data is included in this public repository, so this is operational isolation,
> not access control.

### 4. technique: The proposer skill fights degenerate search: it bans pure parameter variants (identical predict/learn logic with new constants), requires falsifiable hypotheses per candidate, mandatory prototyping on real logged examples, and a self-critique re-read.
file: `reference_examples/text_classification/.claude/skills/meta-harness/SKILL.md`
> The most common failure mode is creating systems that are just parameter variants of existing ones. Check `evolution_summary.jsonl` for what's been tried — parameter sweeps (pool sizes, retrieval counts, context budgets, similarity metrics) almost always regress or tie.
file: `reference_examples/text_classification/.claude/skills/meta-harness/SKILL.md`
> 3. **Self-critique (mandatory):** After implementing, re-read the file and check: does this system introduce a genuinely NEW mechanism, or is it just a parameter variant? If the logic in `predict()` and `learn_from_batch()` is identical to the base except for numbers, REWRITE with a truly novel mechanism.

### 5. technique: Benchmark-overfitting guard: generated harness source is rejected if it contains any forbidden string, a universal denylist (/tests, test_outputs, verifier) plus per-task names and filenames declared in task.toml.
file: `experimental/harbor_meta_harness/controller.py`
> def validate_source(source: str, forbidden: Sequence[str]) -> str | None:
>     """Return a rejection reason, or None for the minimal safe interface."""
>     lowered = source.lower()
>     for item in forbidden:
>         if item.lower() in lowered:
>             return f"forbidden benchmark reference: {item}"
file: `experimental/harbor_meta_harness/controller.py`
> UNIVERSAL_FORBIDDEN = (
>     "/tests",
>     "test_outputs",
>     "verifier",

### 6. instance: The two proposer skills disagree on delegation: the memory-system skill forbids subagents because constraints get lost, while the Terminal-Bench skill splits analysis and implementation into one subagent each. (unmeasured)
file: `reference_examples/text_classification/.claude/skills/meta-harness/SKILL.md`
> Run ONE iteration of memory system evolution. Do all work in the main session — do NOT delegate to subagents. Constraints get lost when you delegate, leading to parameter-only changes and skipped prototyping.
file: `reference_examples/terminal_bench_2/.claude/skills/meta-harness-terminal-bench-2/SKILL.md`
> ### Step 1: Analyze (1 subagent)

### 7. technique: Completion is double-confirmed: the first task_complete call returns the original task, current terminal state and a test-engineer/QA/user checklist, and only a second call ends the episode.
file: `reference_examples/terminal_bench_2/agents/baseline_kira.py`
>             "Are you sure you want to mark the task as complete?\n\n"
file: `reference_examples/terminal_bench_2/agents/baseline_kira.py`
>                 # Handle task completion with double confirmation
>                 if is_task_complete:
>                     if self._pending_completion:
>                         observation = image_read_result
>                     else:
>                         self._pending_completion = True

### 8. technique: Terminal commands end early via an echoed unique marker polled in the pane, markers are stripped before the model sees output, and output is capped at 30000 bytes.
file: `reference_examples/terminal_bench_2/agents/baseline_kira.py`
>         Sends a unique echo marker after each command. If the marker appears in
>         the output before duration_sec, we move on immediately instead of waiting
>         for the full duration. This reduces unnecessary wait time for fast commands.
file: `reference_examples/terminal_bench_2/agents/baseline_kira.py`
>         # Filter out marker lines from output so LLM sees clean output
file: `reference_examples/terminal_bench_2/agents/baseline_kira.py`
>     def _limit_output_length(self, output: str, max_bytes: int = 30000) -> str:

### 9. finding: One Terminal-Bench 2 search iteration (89 tasks x 2 trials, Opus 4.6, concurrency 50) takes about 4-6 hours and costs roughly $500; many failures at high concurrency are API-throughput timeouts, not reasoning failures.
file: `reference_examples/terminal_bench_2/README.md`
> With Opus 4.6 and a high-tier API key, the default 89x2 search run at concurrency `50` takes about 4-6 hours and costs roughly $500 _per iteration_.
file: `reference_examples/terminal_bench_2/README.md`
> - Many failures at higher concurrency are timeout failures caused by insufficient API throughput, not necessarily reasoning failures.
limits: approximate figures; depends on API tier ("Anthropic API tier matters for both speed and failure rate") and on not sharing the key with other projects.

### 10. finding: In the Harbor pilot with gpt-5.4-nano as child model, harness search raised suite scores from a 0.0 seed to 0.5 (TB2 Easy, 4 tasks), 0.7 (HumanEvalFix lite, 10 tasks) and at least 0.75 (CodePDE, 4 tasks), with eval budget 8.
file: `experimental/harbor_meta_harness/README.md`
> The following probe scores came from local runs with `openai/gpt-5.4-nano`.
> They are exploratory results from the same tasks used during optimization.
file: `experimental/harbor_meta_harness/README.md`
> | `suites/tb2-easy.toml` | TB2 Easy | 4 | 0.0 → 0.5 |
> | `suites/humanevalfix-lite.toml` | HumanEvalFix lite | 10 | 0.0 → 0.7 |
> | `suites/codepde.toml` | CodePDE (no `cns1d`) | 4 | 0.0 → ≥0.75; child timeout 900s |
file: `experimental/harbor_meta_harness/README.md`
> Each collection suite uses `eval_budget = 8`; CodePDE and TB2 Easy also set `child_timeout_sec`.
limits: exploratory; scored on the same tasks used during optimization (no held-out set); 4-10 tasks per suite; single model gpt-5.4-nano; "best observed", no trial count stated.
