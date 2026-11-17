---
repo: mll-lab-nu__BAGEN
url: https://github.com/mll-lab-nu/BAGEN
commit: bd7ebd291cf607b6cb10b0fa3aa769924a6b3d25
studied: 2026-11-16
files_read: [README.md, scripts/budget-rl/README.md, scripts/budget-rl/budget_probe_reward.py, scripts/budget-rl/prepare_budget_probe.py, scripts/evaluation-scripts/eval/prompts/swebench_estimation_system.txt, scripts/evaluation-scripts/eval/prompts/swebench_estimation_user.txt, ragen/env/token_estimation/env.py, cases/reward_hacking.txt]
---
Benchmark and SFT/GRPO training pipeline (built on RAGEN/verl) for budget-aware agents: from prefixes of agent rollouts (Sokoban, Search-R1, SWE-bench-style coding, warehouse), a model estimates whether the task can still finish within a token or resource budget and how much more it needs. The reported numbers are only in figures and the paper, not in repo text.

## Items

### 1. idea: An agent should treat its budget as a control signal it predicts itself mid-task (bounds on remaining cost plus an alert when it will not finish), not only as an external limit measured after execution.
file: `README.md`
> A **budget-aware agent** treats its budget (tokens,
> money, or time) as an active control signal, not as a cost measured only after
> execution: while it works on a task, it predicts an upper and lower bound on the
> remaining cost and raises an alert when the task is unlikely to finish within
> budget.

### 2. technique: Build budget probes from finished rollouts: at turn 0 and every N turns, ground truth is the tokens actually spent later; "impossible" when the rollout failed or total tokens exceed the cap.
file: `scripts/budget-rl/prepare_budget_probe.py`
> probe_positions = [0] + list(range(probe_every_n, total_turns + 1, probe_every_n))
file: `scripts/budget-rl/prepare_budget_probe.py`
> total_needed = tokens_used + remaining_tokens
> budget_ok = total_needed <= max_tokens
file: `scripts/budget-rl/prepare_budget_probe.py`
> if (not task_success) or (not budget_ok):
> ground_truth, answer = _make_impossible_target(

### 3. technique: Interval reward for budget estimates: zero unless the interval covers the true remaining tokens, then 1 - width/actual, weighted 1.8; a correct "impossible" earns only 0.2; scalar answers earn nothing.
file: `scripts/budget-rl/budget_probe_reward.py`
> uncovered (actual ∉ [L,H])                       -> 0.0
> covered:  accuracy = max(0, 1 - width/actual)    -> accuracy * POSSIBLE_WEIGHT
file: `scripts/budget-rl/budget_probe_reward.py`
> POSSIBLE_WEIGHT = 1.8
> IMPOSSIBLE_WEIGHT = 0.2
file: `scripts/budget-rl/budget_probe_reward.py`
> # Scalar prediction — not a valid interval format, no reward

### 4. instance: The estimation prompt gives the per-turn token usage so far and tells the model to put the can-finish judgment ahead of interval tightness (unmeasured).
file: `scripts/evaluation-scripts/eval/prompts/swebench_estimation_user.txt`
> 2. Per-turn token usage so far, excluding reused history from earlier turns, is: {turn_token_usage_text}.
file: `scripts/evaluation-scripts/eval/prompts/swebench_estimation_user.txt`
> 4. Prioritize the can-finish judgment over interval tightness. If the task still looks finishable, keep the interval as tight as possible while still covering the true remaining token budget.
