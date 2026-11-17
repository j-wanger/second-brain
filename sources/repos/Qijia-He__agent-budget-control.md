---
repo: Qijia-He__agent-budget-control
url: https://github.com/Qijia-He/agent-budget-control
commit: 72c1274469e08999854dcf7d659eb53905a355a8
studied: 2026-11-16
files_read: [README.md, conformal/scripts/crc_on_holdout_usd.py, conformal/data/action_costs_usd.json, data_generation/scripts/build_sft_router_v1.py, data_generation/agents/code_agent.py, data_generation/core/cascade_runner.py, data_generation/benchmarks/code_env.py, data_generation/configs/base_config.yaml]
---
Research code for ARCHER, a learned recovery router for cheap coding agents: after a cheap model's attempt fails, a fine-tuned small model picks reflect, replan or escalate from the problem and execution feedback, and a Conformal Risk Control layer calibrates a cost penalty to meet a mean-cost budget without retraining.

## Items

### 1. finding: A learned recovery router with CRC at a 2.56 m$ budget solves 0.717 of held-out problems vs 0.636 for a binary cascade at the same cost; always-escalate solves 0.686 at 7.22 m$; router argmax (no budget) solves 0.817 at 5.51 m$.
file: `README.md`
> **Main results (GPT-5.4-nano / GPT-5.4, n=360 held-out test examples):**
>
> | Method | Solve rate | Mean cost (m$) |
> |---|---|---|
> | Always-reflect | 0.275 | 1.24 |
> | Always-replan | 0.453 | 1.59 |
> | Always-escalate | 0.686 | 7.22 |
> | Binary cascade | 0.636 | 2.56 |
> | **Ours — CRC (B = 2.56 m$)** | **0.717** | **2.56** |
> | **Ours — CRC argmax (λ = 0)** | **0.817** | **5.51** |
limits: n=360 held-out test examples; cheap model GPT-5.4-nano, strong model GPT-5.4; router is Qwen3.5-4B full fine-tune; no seeds or trial counts stated in the repo.

### 2. idea: When a cheap agent fails, choose the recovery action (repair with the error, restart from scratch, or escalate to a stronger model) from the failure feedback instead of a fixed cascade order.
file: `README.md`
> When a cheap coding agent fails, should it reflect on the error, replan from scratch, or escalate to a stronger model? We train a supervised **recovery router** that picks among these three actions based on the problem and execution feedback, and wrap it with a **Conformal Risk Control (CRC)** layer that maps any target cost budget to a certified operating point — without retraining the router.

### 3. technique: Budget calibration picks the smallest cost penalty λ whose calibration-set mean cost is under budget minus a Hoeffding margin (delta 0.05), scanning per-example λ breakpoints where the argmax of score minus λ·cost changes.
file: `conformal/scripts/crc_on_holdout_usd.py`
> def policy(probs, costs, lam):
>     return max(CANDIDATES, key=lambda a: probs[a] - lam * costs[a])
>
>
> def hoeffding_eps(n, delta, lo, hi):
>     return (hi - lo) * math.sqrt(math.log(1 / delta) / (2 * n))
file: `conformal/scripts/crc_on_holdout_usd.py`
>     p.add_argument("--delta", type=float, default=0.05)
file: `conformal/scripts/crc_on_holdout_usd.py`
>         target = C - eps_cost
>         feasible = [(lam, calib_vals[lam]) for lam in lambdas if calib_vals[lam]["cost"] <= target]
>         if feasible:
>             best_lam, best_cal = min(feasible, key=lambda x: x[0])

### 4. technique: Router training labels are the cheapest action that passed in offline rollouts (costs reflect 2, replan 2, escalate 13); inputs are only failed first attempts, with the problem cut to 6000 chars and stderr capped at 800 (fail) or 400 (compile error/timeout).
file: `data_generation/scripts/build_sft_router_v1.py`
> PROMPT_CHARS = 6000
> STDERR_CAP_FAIL = 800
> STDERR_CAP_OTHER = 400
>
> COST = {"proceed": 1.0, "reflect": 2.0, "replan": 2.0, "escalate": 13.0}
file: `data_generation/scripts/build_sft_router_v1.py`
> def cheapest_action(rec):
>     """Cheapest action whose verdict==pass. None if oracle_unsolvable."""
>     succ = rec["summary"]["successful_actions"]
>     if not succ:
>         return None
>     return min(succ, key=lambda a: (COST[a], PRIO.index(a)))
file: `data_generation/scripts/build_sft_router_v1.py`
> Router only fires when proceed FAILS (proceed-pass exits the cascade). So we
> filter to records where the proceed call did not pass — those are the only
> inputs the router will ever see at deployment.

### 5. technique: If a model's output holds no parseable code (no "def " after stripping fences), the same call is retried with temperature raised by 0.2 per retry, and token usage is summed across retries for cost accounting.
file: `data_generation/agents/code_agent.py`
> _DEFAULT_PARSE_RETRIES = 1
> _RETRY_TEMP_BUMP = 0.2
file: `data_generation/agents/code_agent.py`
>         while not parseable and n_calls <= self.parse_retries:
>             bumped = base_temperature + _RETRY_TEMP_BUMP * n_calls

### 6. instance: Escalation to the strong model is a cold restart with the plain propose prompt and no error context; an informed variant that shows the weak model's code and test error is kept as an experiment. (unmeasured)
file: `data_generation/agents/code_agent.py`
>     # 注意: 不给 error context, 是 cold-restart (跟 propose 同 system prompt).
>     def escalate(self, problem_prompt: str) -> str:
file: `data_generation/agents/code_agent.py`
> trace (error message) for context — use it to avoid the same mistake, but do
> not assume its approach was on the right track.

### 7. instance: Execution verdicts separate infrastructure failures (sandbox subprocess crashed) from model failures, so infra errors are retried or dropped rather than counted against the agent. (unmeasured)
file: `data_generation/benchmarks/code_env.py`
> VERDICT_PASS          = "pass"
> VERDICT_FAIL          = "fail"
> VERDICT_TIMEOUT       = "timeout"
> VERDICT_COMPILE_ERROR = "compile_error"
> VERDICT_INFRA_ERROR   = "infra_error"   # subprocess 自己挂了, 通常要 retry / drop
