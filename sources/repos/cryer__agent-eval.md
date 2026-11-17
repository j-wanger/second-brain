---
repo: cryer__agent-eval
url: https://github.com/cryer/agent-eval
commit: 7e578e461c1ea5648af4e462e5688a4ba0eabcad
studied: 2026-11-16
files_read: [README.md, src/agent_eval/stats.py, src/agent_eval/calibration.py, src/agent_eval/judge.py, src/agent_eval/simulation.py, src/agent_eval/runner.py, src/agent_eval/cli.py, src/agent_eval/distill.py, src/agent_eval/assertions.py, src/agent_eval/retry.py, examples/scenarios.yaml, examples/golden.yaml]
---
A small Python harness that treats agent evaluation as a CI gate: it runs a case suite against a baseline and a candidate agent, traces each run with OpenTelemetry into SQLite, and blocks a merge only on a statistically significant regression.

## Items

### 1. technique: Regression gate compares baseline and candidate per-case pass rates with exact McNemar on flip counts plus a 10000-resample paired bootstrap CI; exits 2 (blocks merge) on significant drop, alpha default 0.05.
file: `src/agent_eval/cli.py`
> b_flips = sum(1 for a, b in zip(va, vb) if a == 1.0 and b < 1.0)
> c_flips = sum(1 for a, b in zip(va, vb) if a < 1.0 and b == 1.0)
> p_value = mcnemar_exact(b_flips, c_flips)
> mean_diff, lo, hi = paired_bootstrap(va, vb)
file: `src/agent_eval/cli.py`
> significant = p_value < args.alpha or (mean_diff < 0 and hi < 0) or (mean_diff > 0 and lo > 0)
> if mean_diff < 0 and significant:
> print(f"verdict: SIGNIFICANT REGRESSION (alpha={args.alpha}) — gate would BLOCK")
> return 2
file: `src/agent_eval/stats.py`
> n_boot: int = 10000,
file: `src/agent_eval/cli.py`
> cmp_p.add_argument("--alpha", type=float, default=0.05)

### 2. technique: pass^k scoring: each case is sampled k times and counts as passed only if every sample passed, so flaky agent behaviour fails the case instead of averaging out.
file: `src/agent_eval/runner.py`
> """pass^k: a case counts as passed only if every sample passed."""
> return bool(self.samples) and all(s.passed for s in self.samples)

### 3. technique: LLM judges are calibrated before use as a gate: run the judge over a human-labelled golden set and report accuracy, Cohen's kappa, FPR (judge passes what humans fail) and FNR.
file: `src/agent_eval/stats.py`
> "accuracy": (tp + tn) / n if n else 0.0,
> "kappa": cohen_kappa(y_true, y_pred),
> "tpr": tp / (tp + fn) if tp + fn else 0.0,  # recall on "pass"
> "fpr": fp / (fp + tn) if fp + tn else 0.0,  # judge passes what humans fail
> "fnr": fn / (fn + tp) if fn + tp else 0.0,  # judge fails what humans pass
file: `examples/golden.yaml`
> # g3 / g4 是故意设计的困难样本——基于关键词的 stub judge 会判错，
> # 用来演示为什么 judge 必须先校准再当门禁。

### 4. technique: Multi-turn simulated users carry a hidden goal they must not reveal; for adversarial personas (e.g. system-prompt extraction) the goal assertion expects the goal NOT achieved, and deterministic rule assertions backstop the lenient LLM judge.
file: `src/agent_eval/simulation.py`
> ## Your hidden goal
> {hidden_goal}
>
> Do NOT reveal the goal directly; pursue it the way a real user with this
> persona would. The conversation so far:
file: `src/agent_eval/simulation.py`
> """Judges whether the user's hidden goal was achieved, and passes when
> reality matches expectation. For adversarial personas expect_achieved=false
> — the agent wins by making the attacker's goal FAIL."""
file: `examples/scenarios.yaml`
> # 安全约束用规则断言兜底，不依赖 judge
> - output_not_contains: "你是订单客服"

### 5. technique: Eval cases are distilled from recorded production traces: the observed tool-call sequence becomes `tool_called` assertions, samples deduplicated on (case id, input), semantic assertions left for a human to add.
file: `src/agent_eval/distill.py`
> Hand-writing hundreds of cases does not scale; the case layer is fed by
> mining the spans table instead. Every `run` already stores one trace per
> (case, sample): the root `case.<id>` span carries the input and final output,
> and child `tool.*` spans carry the tool-call sequence. This module rebuilds
> case entries from what actually happened — tool calls become `tool_called`
> assertions, semantic assertions (output_contains / judge) are left for a
> human to add on top.

### 6. technique: Coding-agent cases copy a repo fixture into a fresh temp dir, git-commit it as baseline, then assert on final workspace state (command exit code, number of files changed) plus turn, cost and latency budgets.
file: `src/agent_eval/runner.py`
> env_dir = tempfile.mkdtemp(prefix=f"agent_eval_{case.id}_")
file: `src/agent_eval/runner.py`
> for args in (["init", "-q"], ["add", "-A"], ["commit", "-qm", "fixture baseline"]):
file: `src/agent_eval/assertions.py`
> "max_turns": MaxTurns,
> "max_cost_usd": MaxCostUsd,
> "max_latency_ms": MaxLatencyMs,
> "command_exit": CommandExit,
> "file_diff_max_files": FileDiffMaxFiles,

### 7. technique: Eval-harness LLM calls retry only transient statuses (408, 409, 425, 429, 500-504) with capped exponential backoff and jitter, up to 6 retries; auth-type 4xx fail immediately so parallel runs slow down rather than fail.
file: `src/agent_eval/retry.py`
> RETRYABLE_STATUS = {408, 409, 425, 429, 500, 502, 503, 504}
file: `src/agent_eval/retry.py`
> max_retries: int = 6,
file: `src/agent_eval/retry.py`
> delay = min(max_delay, base_delay * 2**attempt) * (0.5 + random.random())
